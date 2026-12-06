"""GA snapshot replacement in the existing FRB Blogs SQLite database."""
import argparse
from contextlib import closing
from datetime import datetime, timezone
import json
import logging
from pathlib import Path
import sqlite3
import sys

from article_sync import exclusive_lock
from ga_collector import validate_config, resolve_dates, collect_property

ROOT = Path(__file__).resolve().parents[1]
DETAIL = 'ga_access_detail'
META = 'ga_access_snapshot'


def quote(name):
    return '"' + name.replace('"', '""') + '"'


def replace_snapshot(db, config, start, end, rows, reports):
    """Only two GA-owned tables are writable. DDL and rows commit together."""
    dims, metrics = config['dimensions'], config['metrics']
    fields = ['service', 'property_id', *dims, *(m['name'] for m in metrics)]
    types = ['TEXT'] * (2 + len(dims)) + [m['type'].upper() for m in metrics]
    columns = ', '.join(f'{quote(n)} {t} NOT NULL' for n, t in zip(fields, types))
    key = ', '.join(quote(n) for n in ['property_id', *dims])
    with db:
        db.execute('BEGIN IMMEDIATE')
        db.execute(f'DROP TABLE IF EXISTS {DETAIL}')
        db.execute(f'CREATE TABLE {DETAIL} ({columns}, PRIMARY KEY ({key}))')
        db.executemany(f'INSERT INTO {DETAIL} VALUES ({",".join("?" for _ in fields)})', rows)
        if db.execute(f'SELECT COUNT(*) FROM {DETAIL}').fetchone()[0] != len(rows):
            raise ValueError('Stored row count mismatch')
        db.execute(f'CREATE TABLE IF NOT EXISTS {META} (id INTEGER PRIMARY KEY CHECK(id=1), start_date TEXT NOT NULL, end_date TEXT NOT NULL, fetched_at TEXT NOT NULL, row_count INTEGER NOT NULL, definition_json TEXT NOT NULL, reports_json TEXT NOT NULL)')
        db.execute(f'DELETE FROM {META}')
        db.execute(f'INSERT INTO {META} VALUES (1,?,?,?,?,?,?)', (
            start, end, datetime.now(timezone.utc).isoformat(timespec='seconds'), len(rows),
            json.dumps(config, ensure_ascii=False), json.dumps(reports, ensure_ascii=False)))


def run(config, article_config, root, client, *, start=None, end=None, log=None):
    log = log or logging.getLogger('frb.ga')
    validate_config(config)
    start, end = resolve_dates(config, start, end)
    path = (root / article_config['paths']['database']).resolve()
    # Reuse existing article batch lock; don't run article initialization/export.
    with exclusive_lock(root/'database'/'article_sync.lock'):
        with closing(sqlite3.connect(path.as_uri() + '?mode=rw', uri=True, timeout=30)) as db:
            if not db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='articles'").fetchone():
                raise ValueError('Existing FRB articles table not found')
            rows, reports = [], []
            for prop in config['properties']:
                result, report = collect_property(client, config, prop, start, end)
                rows.extend(result); reports.append(report)
                log.info('%s: rows=%s pages=%s', prop['service'], len(result), len(report['pages']))
                if any(p['data_loss_from_other_row'] or p['subject_to_thresholding'] or p['sampling'] for p in report['pages']):
                    log.warning('%s: GA report has aggregation/thresholding/sampling metadata; see %s', prop['service'], META)
            # Do not change SQLite at all until every property and page validates.
            replace_snapshot(db, config, start, end, rows, reports)
            log.info('COMMITTED %s..%s rows=%s table=%s', start, end, len(rows), DETAIL)
            return len(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--start', help='YYYY-MM-DD, inclusive')
    parser.add_argument('--end', help='YYYY-MM-DD, inclusive')
    args = parser.parse_args()
    try:
        config = json.loads((ROOT/'config'/'ga_sync.json').read_text(encoding='utf-8-sig'))
        article_config = json.loads((ROOT/'config'/'article_sync.json').read_text(encoding='utf-8-sig'))
        logs = ROOT/article_config['paths']['logs']; logs.mkdir(parents=True, exist_ok=True)
        logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s', handlers=[logging.StreamHandler(),logging.FileHandler(logs/'ga_sync.log',encoding='utf-8')])
        from google.analytics.data_v1beta import BetaAnalyticsDataClient
        run(config, article_config, ROOT, BetaAnalyticsDataClient(), start=args.start, end=args.end)
        return 0
    except Exception as exc:
        logging.getLogger('frb.ga').error('GA sync failed; no partial snapshot committed: %s', exc)
        return 1


if __name__ == '__main__':
    sys.exit(main())

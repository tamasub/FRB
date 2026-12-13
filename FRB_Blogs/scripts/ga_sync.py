"""GA snapshot append-only history in the existing FRB Blogs SQLite database."""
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


LATEST = 'ga_access_latest'
HISTORY_FIELDS = ['snapshot_id', 'fetched_at']


def report_columns(config):
    return {'service': 'TEXT', 'property_id': 'TEXT',
            **{name: 'TEXT' for name in config['dimensions']},
            **{m['name']: m['type'].upper() for m in config['metrics']}}


def table_columns(db, table):
    return {r[1]: r[2].upper() for r in db.execute(f'PRAGMA table_info({quote(table)})')}


def create_history(db, columns):
    db.execute(f'CREATE TABLE {META} (id INTEGER PRIMARY KEY, start_date TEXT NOT NULL, end_date TEXT NOT NULL, fetched_at TEXT NOT NULL, row_count INTEGER NOT NULL, definition_json TEXT NOT NULL, reports_json TEXT NOT NULL)')
    fields = ', '.join(f'{quote(n)} {t}' for n, t in columns.items())
    db.execute(f'CREATE TABLE {DETAIL} (snapshot_id INTEGER NOT NULL REFERENCES {META}(id), fetched_at TEXT NOT NULL, {fields})')
    db.execute(f'CREATE INDEX ga_access_detail_snapshot_idx ON {DETAIL}(snapshot_id)')


def ensure_history(db, columns):
    old = table_columns(db, DETAIL)
    meta = table_columns(db, META)
    if bool(old) != bool(meta):
        raise ValueError('Incomplete GA schema; existing data preserved')
    if not old:
        create_history(db, columns)
    elif 'snapshot_id' not in old:
        # V1 had one metadata record and a dimension-based primary key.
        # Preserve its exact values and original metadata in one atomic migration.
        snapshots = db.execute(f'SELECT * FROM {META}').fetchall()
        if len(snapshots) != 1 or snapshots[0][0] != 1:
            raise ValueError('Unrecognized legacy GA metadata; existing data preserved')
        saved = snapshots[0]
        expected = report_columns(json.loads(saved[5]))
        if old != expected or db.execute(f'SELECT COUNT(*) FROM {DETAIL}').fetchone()[0] != saved[4]:
            raise ValueError('Legacy GA columns/count mismatch; existing data preserved')
        if db.execute("SELECT 1 FROM sqlite_master WHERE tbl_name IN (?,?) AND type IN ('index','trigger') AND sql IS NOT NULL", (DETAIL,META)).fetchone():
            raise ValueError('Custom GA index/trigger found; migration stopped to preserve it')
        for (name,) in db.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"):
            if any(r[2].lower() in (DETAIL,META) for r in db.execute(f'PRAGMA foreign_key_list({quote(name)})')):
                raise ValueError('Foreign key references legacy GA tables; migration stopped')
        fields = ','.join(map(quote, old))
        db.execute(f'CREATE TEMP TABLE ga_legacy_copy AS SELECT {fields} FROM {DETAIL}')
        db.execute(f'DROP TABLE {DETAIL}')
        db.execute(f'DROP TABLE {META}')
        create_history(db, old)
        db.execute(f'INSERT INTO {META} VALUES (?,?,?,?,?,?,?)', saved)
        db.execute(f'INSERT INTO {DETAIL} (snapshot_id,fetched_at,{fields}) SELECT ?,?,{fields} FROM temp.ga_legacy_copy', (saved[0],saved[3]))
        if db.execute(f'SELECT COUNT(*) FROM {DETAIL} WHERE snapshot_id=?', (saved[0],)).fetchone()[0] != saved[4]:
            raise ValueError('Legacy GA migration count mismatch')
        db.execute('DROP TABLE temp.ga_legacy_copy')
    # Schema changes are additive only. Retired fields remain readable in history.
    current = table_columns(db, DETAIL)
    by_lower = {n.lower(): (n,t) for n,t in current.items()}
    for name, kind in columns.items():
        previous = by_lower.get(name.lower())
        if previous is None:
            db.execute(f'ALTER TABLE {DETAIL} ADD COLUMN {quote(name)} {kind}')
        elif previous != (name,kind):
            raise ValueError(f'GA field name/type changed: {name}; existing data preserved')
    db.execute(f'CREATE VIEW IF NOT EXISTS {LATEST} AS SELECT * FROM {DETAIL} WHERE snapshot_id = (SELECT MAX(id) FROM {META})')


def append_snapshot(db, config, start, end, rows, reports):
    """Commit one complete observation, never update/delete prior observations."""
    validate_config(config)
    columns = report_columns(config)
    # Logical key is scoped to this observation, not the entire history.
    seen = set()
    key_end = 2 + len(config['dimensions'])
    for row in rows:
        if len(row) != len(columns):
            raise ValueError('GA detail field count mismatch')
        key = tuple(row[1:key_end])
        if key in seen:
            raise ValueError('Duplicate GA dimension tuple within snapshot')
        seen.add(key)
    stamp = datetime.now(timezone.utc).isoformat(timespec='microseconds')
    with db:
        db.execute('BEGIN IMMEDIATE')
        ensure_history(db, columns)
        cursor = db.execute(f'INSERT INTO {META} (start_date,end_date,fetched_at,row_count,definition_json,reports_json) VALUES (?,?,?,?,?,?)', (
            start, end, stamp, len(rows), json.dumps(config, ensure_ascii=False),
            json.dumps(reports, ensure_ascii=False)))
        snapshot_id = cursor.lastrowid
        fields = ','.join(map(quote, [*HISTORY_FIELDS, *columns]))
        placeholders = ','.join('?' for _ in range(len(columns)+2))
        db.executemany(f'INSERT INTO {DETAIL} ({fields}) VALUES ({placeholders})',
                       ((snapshot_id, stamp, *row) for row in rows))
        if db.execute(f'SELECT COUNT(*) FROM {DETAIL} WHERE snapshot_id=?', (snapshot_id,)).fetchone()[0] != len(rows):
            raise ValueError('Stored row count mismatch')
    return snapshot_id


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
            snapshot_id = append_snapshot(db, config, start, end, rows, reports)
            log.info('COMMITTED snapshot_id=%s %s..%s added_rows=%s table=%s', snapshot_id, start, end, len(rows), DETAIL)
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

"""FRB Blogs batch entrypoint. Python 3.10+; standard library only."""
import argparse
import json
import logging
import os
from pathlib import Path
import sqlite3
import sys
from contextlib import contextmanager, closing
from collector_qiita import collect
from collector_hatena import collect as collect_hatena
from collector_note import collect as collect_note
from collector_zenn import collect as collect_zenn
from repository import connect, apply_articles, reset_platform
from markdown_exporter import export_all

ROOT = Path(__file__).resolve().parents[1]

@contextmanager
def exclusive_lock(path):
    """OS lock auto-released on exit/crash; file itself can remain."""
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('a+b') as file:
        if file.tell()==0:
            file.write(b'0'); file.flush()
        file.seek(0)
        if os.name=='nt':
            import msvcrt
            msvcrt.locking(file.fileno(),msvcrt.LK_NBLCK,1)
        else:
            import fcntl
            fcntl.flock(file.fileno(),fcntl.LOCK_EX|fcntl.LOCK_NB)
        try:
            yield
        finally:
            file.seek(0)
            if os.name=='nt': msvcrt.locking(file.fileno(),msvcrt.LK_UNLCK,1)
            else: fcntl.flock(file.fileno(),fcntl.LOCK_UN)

def run(config, root, mode, *, collector=collect, hatena_collector=collect_hatena, note_collector=collect_note, zenn_collector=collect_zenn, log=None):
    log = log or logging.getLogger('frb')
    paths = config['paths']
    db_path = root/paths['database']
    out_path = root/paths['export']
    with exclusive_lock(root/'database'/'article_sync.lock'):
        if mode == 'reset-hatena' and not db_path.is_file():
            raise ValueError('Existing article database not found; reset cancelled')
        with closing(connect(db_path)) as db:
            return run_locked(config, root, mode, db, db_path, out_path, collector, hatena_collector, note_collector, zenn_collector, log)

def run_locked(config, root, mode, db, db_path, out_path, collector, hatena_collector, note_collector, zenn_collector, log):
    failed = False
    if mode == 'reset-hatena':
        count, backup = reset_platform(db, db_path, 'hatena', db_path.parent/'backups')
        log.info('Hatena local reset: deleted=%s backup=%s', count, backup or 'not needed')
    if mode != 'reset-hatena':
        for platform, source_collector in (('qiita', collector), ('hatena', hatena_collector), ('note', note_collector), ('zenn', zenn_collector)):
            source = config.get(platform, {})
            if mode == 'export' or not source.get('enabled', bool(source)):
                continue
            try:
                # Each platform initializes independently, even with an existing Qiita DB.
                empty = db.execute('SELECT 1 FROM articles WHERE platform=? LIMIT 1',(platform,)).fetchone() is None
                full = mode=='full' or empty
                if empty and mode=='daily': log.info('%s: automatic initial FULL',platform)
                if platform == 'hatena' and not empty:
                    # One configured blog per platform; prevent cross-blog deletion candidates.
                    for row in db.execute('SELECT raw_data FROM articles WHERE platform=?',(platform,)):
                        if json.loads(row['raw_data']).get('blog_id') != source['blog_id']:
                            raise ValueError('Hatena blog_id differs from existing articles; use the original blog')
                log.info('%s: START %s', platform, 'FULL' if full else 'DAILY')
                kwargs = dict(full=full, limit=config['daily_limit'])
                if platform == 'zenn' and not full:
                    # Existing normalized rows and original edit markers; no schema migration.
                    kwargs['known_articles'] = {row['article_id']: row for row in db.execute(
                        "SELECT article_id,title,url,published_at,updated_at,raw_data,is_deleted_candidate,"
                        "(body_format='html' AND length(trim(body))>0 AND length(trim(body_markdown))>0) AS has_body "
                        "FROM articles WHERE platform=?", (platform,))}
                articles, complete = source_collector(source, **kwargs)
                counts = apply_articles(db,platform,articles,full=full and complete and platform not in ('note', 'zenn'),category=config['default_category'])
                log.info('%s %s: received=%s verified_complete=%s %s',platform,'FULL' if full else 'DAILY',len(articles),complete,counts)
                if full and not complete:
                    log.warning('%s: full list completeness not verified; no deletion candidates marked',platform)
            except Exception:
                failed = True
                log.exception('%s collection/update failed; previous data preserved',platform)
    try:
        total,changed = export_all(db,out_path,config['category_filenames'])
        log.info('Markdown: files=%s changed=%s output=%s',total,changed,out_path)
    except Exception:
        log.exception('Markdown export failed (DB changes already committed, if any; rerun export_only.bat)')
        failed = True
    return int(failed)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--mode',choices=['full','daily','export','reset-hatena'],default='daily')
    args = parser.parse_args()
    if args.mode == 'reset-hatena':
        print('Delete only local Hatena articles, including their category and memo. A DB backup will be created first. No remote deletion.')
        try:
            confirmed = input('Type RESET HATENA to proceed: ') == 'RESET HATENA'
        except (EOFError, KeyboardInterrupt):
            confirmed = False
        if not confirmed:
            print('Cancelled; no changes.')
            return 1
    config = json.loads((ROOT/'config'/'article_sync.json').read_text(encoding='utf-8-sig'))
    logs = ROOT/config['paths']['logs']; logs.mkdir(parents=True,exist_ok=True)
    logging.basicConfig(level=logging.INFO,format='%(asctime)s %(levelname)s %(message)s',handlers=[logging.StreamHandler(),logging.FileHandler(logs/'article_sync.log',encoding='utf-8')])
    log = logging.getLogger('frb')
    log.info('START mode=%s',args.mode)
    try:
        code=run(config,ROOT,args.mode,log=log)
    except (OSError,sqlite3.Error,ValueError):
        log.exception('Batch failed (including another active batch)')
        code=1
    log.info('END exit=%s',code)
    return code

if __name__=='__main__':
    sys.exit(main())

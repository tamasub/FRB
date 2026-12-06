"""Single-table SQLite article repository. Never changes human-owned fields on sync."""
import json
import hashlib
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from contextlib import closing
import tempfile

SCHEMA = Path(__file__).with_name('schema.sql')
OWNED = ('title', 'url', 'published_at', 'updated_at', 'tags', 'body', 'body_format', 'body_markdown')

def now():
    return datetime.now(timezone.utc).isoformat(timespec='seconds')

def json_text(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))

def connect(path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path, timeout=30)
    db.row_factory = sqlite3.Row
    db.execute('PRAGMA busy_timeout=30000')
    db.executescript(SCHEMA.read_text(encoding='utf-8'))
    return db

def apply_articles(db, platform, articles, *, full=False, category='unclassified'):
    """Apply a validated collection atomically; full=True only for complete snapshots."""
    stamp = now()
    counts = dict(inserted=0, updated=0, unchanged=0, candidates=0, restored=0)
    seen = set()
    with db:
        # Serialize writers before reading existing state.
        db.execute('BEGIN IMMEDIATE')
        for item in articles:
            aid = item['article_id']
            if not aid or aid in seen:
                raise ValueError(f'invalid or duplicate article ID: {aid!r}')
            seen.add(aid)
            fields = {key: item[key] for key in OWNED}
            digest = hashlib.sha256(json_text(fields).encode('utf-8')).hexdigest()
            old = db.execute('SELECT content_hash, is_deleted_candidate FROM articles WHERE platform=? AND article_id=?', (platform, aid)).fetchone()
            if old is None:
                row = dict(platform=platform, article_id=aid, category=category, **fields,
                           content_hash=digest, first_fetched_at=stamp, last_fetched_at=stamp,
                           last_changed_at=stamp, raw_data=item['raw_data'])
                db.execute(f"INSERT INTO articles ({','.join(row)}) VALUES ({','.join(':'+k for k in row)})", row)
                counts['inserted'] += 1
            else:
                changed = old['content_hash'] != digest
                counts['updated' if changed else 'unchanged'] += 1
                counts['restored'] += int(old['is_deleted_candidate'])
                row = dict(**fields, content_hash=digest, last_fetched_at=stamp, raw_data=item['raw_data'],
                           platform=platform, article_id=aid)
                sql = ','.join(k+'=:'+k for k in (*OWNED, 'content_hash', 'last_fetched_at', 'raw_data'))
                if changed:
                    sql += ',last_changed_at=:last_changed_at'
                    row['last_changed_at'] = stamp
                db.execute('UPDATE articles SET '+sql+',is_deleted_candidate=0,deleted_candidate_at=NULL,deleted_candidate_reason=NULL WHERE platform=:platform AND article_id=:article_id', row)
        if full:
            # No candidate decision can be made from a partial/daily list.
            for old in db.execute('SELECT article_id FROM articles WHERE platform=? AND is_deleted_candidate=0', (platform,)).fetchall():
                if old['article_id'] not in seen:
                    db.execute('UPDATE articles SET is_deleted_candidate=1,deleted_candidate_at=?,deleted_candidate_reason=? WHERE platform=? AND article_id=?',
                               (stamp, 'absent_from_complete_public_listing', platform, old['article_id']))
                    counts['candidates'] += 1
    return counts


def reset_platform(db, db_path, platform, backup_dir):
    """Explicit local reset only; back up all rows before deleting one platform."""
    backup_dir = Path(backup_dir)
    with db:
        # Block external writers across backup and deletion. A second read-only
        # connection can copy the last committed state under this reserved lock.
        db.execute('BEGIN IMMEDIATE')
        count = db.execute('SELECT count(*) FROM articles WHERE platform=?', (platform,)).fetchone()[0]
        if not count:
            return 0, None
        backup_dir.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=backup_dir, prefix=f'before_reset_{platform}_', suffix='.db', delete=False) as tmp:
            backup = Path(tmp.name)
        try:
            uri = Path(db_path).resolve().as_uri() + '?mode=ro'
            with closing(sqlite3.connect(uri, uri=True)) as source, closing(sqlite3.connect(backup)) as target:
                source.backup(target)
                if target.execute('PRAGMA quick_check').fetchone()[0] != 'ok':
                    raise sqlite3.DatabaseError('Reset backup integrity check failed')
        except BaseException:
            backup.unlink(missing_ok=True)
            raise
        deleted = db.execute('DELETE FROM articles WHERE platform=?', (platform,)).rowcount
        if deleted != count:
            raise sqlite3.DatabaseError('Reset row count changed')
    return deleted, backup

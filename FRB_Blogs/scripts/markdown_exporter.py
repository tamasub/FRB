"""Render full DB snapshots per category; do not modify source articles."""
import hashlib
import json
import os
import re
import tempfile
from collections import defaultdict
from datetime import datetime, timezone, timedelta
from pathlib import Path

JST = timezone(timedelta(hours=9))

def date_key(text):
    try:
        d = datetime.fromisoformat(text.replace('Z','+00:00'))
        return d.replace(tzinfo=timezone.utc) if d.tzinfo is None else d
    except (ValueError, AttributeError):
        return datetime.min.replace(tzinfo=timezone.utc)

def display_date(text):
    d = date_key(text)
    return d.astimezone(JST).strftime('%Y-%m-%d %H:%M:%S JST') if d.year>1 else (text or '不明')

def category_slug(category):
    return re.sub(r'[^a-zA-Z0-9_\-\u3040-\u30ff\u3400-\u9fff]', '_', category)[:60].strip('_') or 'category'

def legacy_filename(category):
    # Migration only: identify files produced by the former automatic naming rule.
    return f'{category_slug(category)}_{hashlib.sha256(category.encode()).hexdigest()[:10]}_All.md'

def validate_filename(name):
    if not isinstance(name,str) or not re.fullmatch(r'[^<>:"/\\|?*\x00-\x1f]+\.md',name,re.I) or name.startswith('.') or name.rstrip(' .')!=name or name.split('.')[0].upper() in {'CON','PRN','AUX','NUL',*(f'COM{i}' for i in range(1,10)),*(f'LPT{i}' for i in range(1,10))}:
        raise ValueError(f'Unsafe export filename: {name!r}')
    return name

def filename(category, mappings):
    name = validate_filename(mappings.get(category, f'{category_slug(category)}_All.md'))
    # Apply once, including explicitly configured category filenames.
    return 'Blog_' + (name[5:] if name[:5].casefold() == 'blog_' else name)

def atomic_write(path, text):
    data = text.encode('utf-8')
    if path.exists() and path.read_bytes()==data:
        return False
    fd,tmp = tempfile.mkstemp(dir=path.parent,prefix='.'+path.name+'.',suffix='.tmp')
    try:
        with os.fdopen(fd,'wb') as out:
            out.write(data)
            out.flush()
            os.fsync(out.fileno())
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)
    return True

def one_line(text):
    return ' '.join(str(text).splitlines())

def render(category, rows):
    parts = [f'<!-- FRB_Blogs generated; category={one_line(category).replace("--", "—")} -->\n\n# {one_line(category)} — 記事一覧\n\n記事数: {len(rows)}\n']
    for row in rows:
        tags = json.loads(row['tags'])
        names = [t.get('name','') if isinstance(t,dict) else str(t) for t in tags]
        meta = [f'# {display_date(row["published_at"])} — {one_line(row["title"])}',
                f'- Platform: {row["platform"]}', f'- URL: {row["url"]}',
                f'- 更新日時: {display_date(row["updated_at"])}',
                f'- Tags: {", ".join(names)}']
        if row['is_deleted_candidate']:
            meta.append('- 公開状態: 削除候補（最終取得時の本文を保持）')
        parts.append('\n'.join(meta)+'\n\n'+row['body_markdown'])
    return '\n\n---\n\n'.join(parts)+'\n'

def export_all(db, folder, mappings):
    folder = Path(folder)
    folder.mkdir(parents=True,exist_ok=True)
    manifest_path = folder/'.frb_exports.json'
    previous = json.loads(manifest_path.read_text(encoding='utf-8')) if manifest_path.exists() else {}
    groups = defaultdict(list)
    for row in db.execute('SELECT * FROM articles'):
        groups[row['category']].append(row)
    # Keep configured/previous categories as empty generated files if their last article moves.
    all_categories = set(groups) | set(mappings) | set(previous)
    targets = {cat: filename(cat,mappings) for cat in sorted(all_categories)}
    if len({n.casefold() for n in targets.values()}) != len(targets):
        raise ValueError('Export filenames collide (case-insensitive)')
    # Ordinary mapping changes retain the existing empty-file behavior.
    # Obsolete unprefixed/hash names are removed only when ownership is verified.
    active = {n.casefold() for n in targets.values()}
    plans = []
    obsolete = []
    for cat,name in targets.items():
        rows = sorted(groups[cat],key=lambda r:(date_key(r['published_at']),r['platform'],r['article_id']),reverse=True)
        plans.append((name,render(cat,rows)))
    for cat,old in previous.items():
        if old != targets.get(cat) and isinstance(old,str) and old.casefold() not in active:
            validate_filename(old)
            if not old.startswith('Blog_') or old == 'Blog_' + legacy_filename(cat):
                path = folder/old
                marker = render(cat,[]).splitlines()[0].encode('utf-8')
                if path.is_file() and not path.is_symlink():
                    with path.open('rb') as existing:
                        if existing.readline().rstrip(b'\r\n') == marker:
                            obsolete.append(path)
            else:
                plans.append((old,render(cat,[])))
    # Build all content before touching any file. Each file is replaced atomically.
    changed = sum(atomic_write(folder/name,text) for name,text in plans)
    # Publish replacement files before removing obsolete generated files.
    for path in obsolete:
        path.unlink()
        changed += 1
    atomic_write(manifest_path,json.dumps(targets,ensure_ascii=False,indent=2)+'\n')
    return len(targets),changed

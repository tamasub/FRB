"""Create a shareable source snapshot, excluding runtime/user article data."""
from datetime import datetime
from pathlib import Path
import argparse
import zipfile
import sqlite3
import tempfile
from contextlib import closing

ROOT = Path(__file__).resolve().parents[1]

def make_zip(root, include_data=False):
    root=Path(root).resolve()
    parent=root.parent
    stamp=datetime.now().strftime('%Y%m%d_%H%M%S_%f')
    destination=parent/f'FRB_Blogs_{stamp}.zip'
    files=[]
    for dirname, suffixes in [('scripts',{'.py','.sql','.ps1'}),('tests',{'.py','.json','.md'}),('config',{'.json'})]:
        for p in (root/dirname).rglob('*'):
            if p.is_file() and not p.is_symlink() and p.suffix.lower() in suffixes and '__pycache__' not in p.parts:
                # Configuration is explicitly public; no credential files.
                if dirname=='config' and p.relative_to(root/'config').as_posix() not in {'article_sync.json', 'ga_sync.json'}: continue
                files.append(p)
    files.extend(p for p in root.iterdir() if p.is_file() and p.suffix.lower() in {'.bat','.md'})
    root_batch=parent/'make_FRB_Blogs_zip.bat'
    if root_batch.is_file(): files.append(root_batch)
    try:
        with zipfile.ZipFile(destination,'x',compression=zipfile.ZIP_DEFLATED) as archive:
            for p in sorted(set(files)):
                archive.write(p,p.relative_to(parent).as_posix())
            if include_data:
                # SQLite backup API gives a consistent DB even if there is an active reader/writer.
                source=root/'database'/'frb_articles.db'
                if source.is_file():
                    with tempfile.TemporaryDirectory() as temp:
                        copy=Path(temp)/source.name
                        with closing(sqlite3.connect(source.as_uri()+'?mode=ro',uri=True)) as a, closing(sqlite3.connect(copy)) as b:
                            a.backup(b)
                        archive.write(copy,'FRB_Blogs/database/frb_articles.db')
        return destination
    except Exception:
        destination.unlink(missing_ok=True)
        raise

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--include-data',action='store_true',help='Include a consistent DB snapshot (contains article data and your category/memo).')
    args=parser.parse_args()
    print(make_zip(ROOT,args.include_data))

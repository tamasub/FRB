"""Record file-level physical SLOC snapshots using Git, cloc and SQLite."""
import argparse
from contextlib import closing
from datetime import datetime
from fnmatch import fnmatchcase
import hashlib
import json
from pathlib import Path
import sqlite3
import shutil
import stat
import subprocess
import sys
import tempfile
import uuid

BASE = Path(__file__).resolve().parent
SCHEMA = """
CREATE TABLE IF NOT EXISTS measurement_runs (
    measurement_id TEXT PRIMARY KEY,
    measured_at TEXT NOT NULL,
    measured_date TEXT NOT NULL,
    counter_version TEXT NOT NULL,
    scope_id TEXT NOT NULL,
    config_json TEXT NOT NULL,
    file_count INTEGER NOT NULL,
    code_lines INTEGER NOT NULL,
    definition_lines INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS step_counts (
    id INTEGER PRIMARY KEY,
    measurement_id TEXT NOT NULL REFERENCES measurement_runs(measurement_id),
    measured_at TEXT NOT NULL,
    measured_date TEXT NOT NULL,
    scope_id TEXT NOT NULL,
    repository TEXT NOT NULL,
    file_path TEXT NOT NULL,
    extension TEXT NOT NULL,
    category TEXT NOT NULL CHECK(category IN ('implementation','test','definition','data')),
    language TEXT NOT NULL,
    total_lines INTEGER NOT NULL CHECK(total_lines >= 0),
    blank_lines INTEGER NOT NULL CHECK(blank_lines >= 0),
    comment_lines INTEGER NOT NULL CHECK(comment_lines >= 0),
    code_lines INTEGER NOT NULL CHECK(code_lines >= 0),
    definition_lines INTEGER NOT NULL CHECK(definition_lines >= 0),
    data_lines INTEGER NOT NULL CHECK(data_lines >= 0),
    CHECK(total_lines = blank_lines + comment_lines + code_lines + definition_lines + data_lines),
    UNIQUE(measurement_id, repository, file_path)
);
CREATE INDEX IF NOT EXISTS ix_step_counts_run ON step_counts(measurement_id);
CREATE INDEX IF NOT EXISTS ix_step_counts_date_repo ON step_counts(measured_date, repository, category);
"""


def run(command, cwd=None):
    try:
        return subprocess.run(command, cwd=cwd, check=True, capture_output=True).stdout
    except FileNotFoundError as exc:
        raise RuntimeError(f"Required command not found: {command[0]}") from exc
    except subprocess.CalledProcessError as exc:
        raise RuntimeError(f"Command failed ({exc.returncode}): {command[0]}: "
                           + (exc.stderr or exc.stdout).decode('utf-8', errors='replace')) from exc


def extensions(values):
    return {'.' + value.lower().lstrip('.') for value in values}


def is_link(path):
    return path.is_symlink() or bool(getattr(path.lstat(), 'st_file_attributes', 0)
                                    & getattr(stat, 'FILE_ATTRIBUTE_REPARSE_POINT', 0))


def candidates(root, config):
    # Use Git's own ignore rules, include tracked and nonignored untracked worktree files.
    if not root.is_dir():
        raise ValueError(f"Repository not found: {root}")
    git_root = Path(run(['git', 'rev-parse', '--show-toplevel'], root).decode('utf-8').strip()).resolve()
    if git_root != root:
        raise ValueError(f"Not a Git repository root: {root}")
    names = run(['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard'], root).decode('utf-8').split('\0')
    code_ext = extensions(config['extensions'])
    def_ext = extensions(config['definition_extensions'])
    skip = {d.casefold() for d in config['exclude_dirs']}
    tests = {d.casefold() for d in config['test_dirs']}
    globs = [g.casefold() for g in config['exclude_globs']]
    result = {}
    for name in sorted(set(names)):
        if not name:
            continue
        rel = Path(name)
        ext = rel.suffix.lower()
        dirs = [part.casefold() for part in rel.parts[:-1]]
        if ext not in code_ext | def_ext or any(d in skip or d.startswith(('.venv_', 'venv_')) for d in dirs):
            continue
        if any(fnmatchcase(name.casefold(), g) for g in globs):
            continue
        path = root / rel
        if not path.exists():  # A tracked file deleted from the current worktree.
            continue
        if not path.is_file() or any(is_link(root.joinpath(*rel.parts[:i])) for i in range(1, len(rel.parts) + 1)):
            continue
        if '\n' in name or '\r' in name:
            raise ValueError(f"Unsupported newline in path: {name!r}")
        if ext in def_ext:
            # JSON may be ordinary data, not necessarily a reusable Def. Keep them distinct.
            stem = rel.stem.casefold()
            category = 'definition' if ext == '.viewdef' or any(t in dirs for t in ('defs','fielddefs','definitions')) or 'view_def' in stem or 'viewdef' in stem or 'field_def' in stem or 'fielddef' in stem else 'data'
        else:
            category = 'test' if tests.intersection(dirs) or rel.name.lower().startswith('test_') or '.test.' in rel.name.lower() or '.spec.' in rel.name.lower() else 'implementation'
        result[name] = (ext, category)
    return result


def count_repository(root, config):
    selected = candidates(root, config)
    if not selected:
        raise ValueError(f"No matching files: {root}")
    # Definition/data files are measured physically, not treated as executable SLOC.
    # JSON's whitespace formatting must not be mistaken for a count of Def assets.
    rows = {}
    source = []
    for name, (ext, category) in selected.items():
        if category in ('definition', 'data'):
            raw = (root / name).read_bytes()
            text = raw.decode('utf-8-sig')
            lines = text.splitlines()
            blank = sum(not line.strip() for line in lines)
            rows[name] = (ext, category, 'JSON' if ext == '.json' else ext[1:], len(lines), blank, 0, 0, len(lines)-blank if category == 'definition' else 0, len(lines)-blank if category == 'data' else 0)
        elif (root / name).stat().st_size == 0:
            rows[name] = (ext, category, 'empty', 0, 0, 0, 0, 0, 0)
        else:
            source.append(name)
    if source:
        # cloc on Windows can skip paths containing characters outside its
        # current code page. Keep the original path in SQLite, and count a
        # byte-for-byte copy under an ASCII alias with the original suffix.
        ordinary = {name: name for name in source if name.isascii()}
        unicode_names = [name for name in source if not name.isascii()]
        if ordinary:
            rows.update(count_source_files(root, ordinary, selected, config))
        if unicode_names:
            with tempfile.TemporaryDirectory() as tmp:
                staging = Path(tmp)
                aliases = {}
                for index, name in enumerate(unicode_names):
                    alias = f'file_{index:08d}{selected[name][0]}'
                    shutil.copyfile(root / name, staging / alias)
                    aliases[alias] = name
                rows.update(count_source_files(staging, aliases, selected, config,
                                               local_report=True))
    return rows


def count_source_files(root, paths, selected, config, local_report=False):
    """Count paths relative to root, mapping aliases back to original names."""
    # Staging uses relative ASCII arguments even if the user's TEMP directory
    # contains Unicode. Existing repository calls keep the external report.
    with tempfile.TemporaryDirectory(dir=root if local_report else None) as tmp:
        list_path = Path(tmp) / 'files.txt'
        report = Path(tmp) / 'report.json'
        list_path.write_text(''.join(f'./{name}\n' for name in paths), encoding='utf-8')
        list_arg = list_path.relative_to(root) if local_report else list_path
        report_arg = report.relative_to(root) if local_report else report
        run(config['cloc_command'] + ['--by-file', '--json', '--quiet', '--skip-uniqueness', '--unicode',
                                      f'--list-file={list_arg}', f'--out={report_arg}'], root)
        if not report.is_file():
            raise RuntimeError(f"cloc produced no report: {root}")
        data = json.loads(report.read_text(encoding='utf-8-sig'))
    expected = {str((root / alias).resolve()): name for alias, name in paths.items()}
    rows = {}
    for key, value in data.items():
        if key in ('header', 'SUM'):
            continue
        absolute = str((root / key).resolve())
        if absolute not in expected:
            raise ValueError(f"Unexpected or duplicate cloc path: {key}")
        name = expected.pop(absolute)
        ext, category = selected[name]
        blank, comment, code = (value[k] for k in ('blank', 'comment', 'code'))
        if any(type(n) is not int or n < 0 for n in (blank, comment, code)):
            raise ValueError(f"Invalid cloc counts: {name}")
        rows[name] = (ext, category, value['language'], blank+comment+code, blank, comment, code, 0, 0)
    if expected:
        raise ValueError('cloc did not count selected files (check extensions/encoding): ' + ', '.join(expected.values()))
    return rows


def init_db(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with closing(sqlite3.connect(path)) as db:
        db.executescript(SCHEMA)


def record(config, db_path):
    counter_version = run(config['cloc_command'] + ['--version']).decode('utf-8').strip()
    if not counter_version:
        raise ValueError('cloc version is empty')
    if extensions(config['extensions']) & extensions(config['definition_extensions']):
        raise ValueError('Code and definition extensions overlap')
    now = datetime.now().astimezone()
    stamp, date = now.isoformat(timespec='seconds'), now.date().isoformat()
    mid = str(uuid.uuid4())
    scope = {k: v for k, v in config.items() if k not in ('database', 'cloc_command')}
    scope_id = hashlib.sha256(json.dumps([1, scope, counter_version], sort_keys=True, ensure_ascii=False).encode('utf-8')).hexdigest()[:16]
    all_rows = []
    for repo, path in config['repositories'].items():
        root = Path(path).expanduser().resolve()
        print(f'Measuring {repo}: {root}', flush=True)
        rows = count_repository(root, config)
        all_rows.extend((mid, stamp, date, scope_id, repo, name, *values) for name, values in rows.items())
    if not all_rows:
        raise ValueError('No measurements')
    code = sum(r[12] for r in all_rows if r[7] == 'implementation')
    defs = sum(r[13] for r in all_rows)
    # Publish only a complete measurement, in a single transaction.
    init_db(db_path)
    with closing(sqlite3.connect(db_path)) as db, db:
        db.execute('PRAGMA foreign_keys=ON')
        db.execute('INSERT INTO measurement_runs VALUES (?,?,?,?,?,?,?,?,?)',
                   (mid, stamp, date, counter_version, scope_id, json.dumps(config, ensure_ascii=False), len(all_rows), code, defs))
        db.executemany('''INSERT INTO step_counts(measurement_id, measured_at, measured_date, scope_id, repository, file_path,
          extension, category, language, total_lines, blank_lines, comment_lines, code_lines, definition_lines, data_lines)
          VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)''', all_rows)
    print(f'OK: {len(all_rows):,} files; implementation {code:,} lines; definitions {defs:,} nonblank lines')
    print(f'DB: {db_path}\nMeasurement: {mid}')
    return mid


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', type=Path, default=BASE/'step_count_config.json')
    parser.add_argument('--init-only', action='store_true')
    args = parser.parse_args()
    try:
        config_path = args.config.resolve()
        config = json.loads(config_path.read_text(encoding='utf-8-sig'))
        db_path = (config_path.parent / config['database']).resolve()
        if args.init_only:
            init_db(db_path)
            print(f'DB ready: {db_path}')
        else:
            record(config, db_path)
        return 0
    except (OSError, ValueError, RuntimeError, sqlite3.Error, KeyError, TypeError) as exc:
        print(f'ERROR: {exc}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())

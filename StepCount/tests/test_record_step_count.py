import json
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import record_step_count as target


class StepCountTest(unittest.TestCase):
    def test_snapshot_append_and_failure(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            repo = base / 'repository'; repo.mkdir()
            subprocess.run(['git', 'init', '-q', str(repo)], check=True)
            (repo/'a.py').write_text('# comment\n\nx = 1\n', encoding='utf-8')
            (repo/'tests').mkdir(); (repo/'tests/test_a.py').write_text('assert True\n')
            (repo/'defs').mkdir(); (repo/'defs/sample.json').write_text('{\n  "id": "sample"\n}\n')
            (repo/'data.json').write_text('{}\n')
            (repo/'node_modules').mkdir(); (repo/'node_modules/skip.py').write_text('x=1\n')
            (repo/'.gitignore').write_text('ignored.py\n'); (repo/'ignored.py').write_text('x=1\n')
            (repo/'empty.py').touch()
            config = json.loads((target.BASE/'step_count_config.json').read_text())
            config['repositories'] = {'test_repo': str(repo)}
            db_path = base/'step_count.db'
            real_run = target.run
            def cloc_stub(command, cwd=None):
                if command[0] != 'cloc':
                    return real_run(command, cwd)
                if '--version' in command:
                    return b'2.10\n'
                list_path = Path(next(x.split('=',1)[1] for x in command if x.startswith('--list-file=')))
                out = Path(next(x.split('=',1)[1] for x in command if x.startswith('--out=')))
                self.assertEqual(set(list_path.read_text().splitlines()), {'./a.py', './tests/test_a.py'})
                out.write_text(json.dumps({'header': {}, './a.py': {'language':'Python','blank':1,'comment':1,'code':1}, './tests/test_a.py':{'language':'Python','blank':0,'comment':0,'code':1},'SUM':{}}))
                return b''
            target.init_db(db_path)
            with patch.object(target,'run', side_effect=cloc_stub):
                first = target.record(config,db_path); second = target.record(config,db_path)
            self.assertNotEqual(first,second)
            with sqlite3.connect(db_path) as db:
                self.assertEqual(db.execute('select count(*) from measurement_runs').fetchone()[0],2)
                self.assertEqual(db.execute('select category, sum(code_lines), sum(definition_lines), sum(data_lines) from step_counts where measurement_id=? group by category order by category',(first,)).fetchall(), [('data',0,0,1),('definition',0,3,0),('implementation',1,0,0),('test',1,0,0)])
                self.assertEqual(db.execute('select count(*) from step_counts').fetchone()[0],10)
            config['repositories']['missing'] = str(base/'missing')
            with patch.object(target,'run',side_effect=cloc_stub), self.assertRaises(ValueError):
                target.record(config,db_path)
            with sqlite3.connect(db_path) as db:
                self.assertEqual(db.execute('select count(*) from measurement_runs').fetchone()[0],2)
            target.init_db(db_path)
            with sqlite3.connect(db_path) as db:
                self.assertEqual(db.execute('select count(*) from measurement_runs').fetchone()[0],2)

    def test_unicode_paths_use_ascii_aliases_and_preserve_original_paths(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            repo = base / 'repository'; repo.mkdir()
            subprocess.run(['git', 'init', '-q', str(repo)], check=True)
            originals = {
                '_★release_FRBLaunch_GUI.ps1': b'\xef\xbb\xbf# comment\r\nWrite-Host 1\r\n',
                '_★run_windows.bat': b'@echo off\nREM comment\n',
                '日本語/a.py': b'# comment\nx=1\n',
            }
            for name, content in originals.items():
                path = repo / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content)
            config = json.loads((target.BASE/'step_count_config.json').read_text())
            config['repositories'] = {'test_repo': str(repo)}
            db_path = base/'step_count.db'
            real_run = target.run
            missing = False
            def cloc_stub(command, cwd=None):
                if command[0] != 'cloc':
                    return real_run(command, cwd)
                if '--version' in command:
                    return b'2.10\n'
                self.assertNotEqual(cwd, repo)
                list_arg = next(x.split('=',1)[1] for x in command if x.startswith('--list-file='))
                out_arg = next(x.split('=',1)[1] for x in command if x.startswith('--out='))
                self.assertTrue(list_arg.isascii() and out_arg.isascii())
                self.assertFalse(Path(list_arg).is_absolute())
                paths = (cwd / list_arg).read_text().splitlines()
                self.assertEqual(len(paths), len(originals))
                self.assertTrue(all(path.isascii() for path in paths))
                self.assertEqual({Path(path).suffix: (cwd/path).read_bytes() for path in paths},
                                 {Path(name).suffix: content for name, content in originals.items()})
                data = {path: {'language': 'test', 'blank': 0, 'comment': 1, 'code': 1} for path in paths}
                if missing:
                    data.pop(paths[0])
                (cwd / out_arg).write_text(json.dumps(data))
                return b''
            with patch.object(target, 'run', side_effect=cloc_stub):
                target.record(config, db_path)
                missing = True
                with self.assertRaisesRegex(ValueError, 'cloc did not count selected files'):
                    target.record(config, db_path)
            with sqlite3.connect(db_path) as db:
                self.assertEqual(db.execute('select count(*) from measurement_runs').fetchone()[0], 1)
                self.assertEqual(dict(db.execute('select file_path, code_lines from step_counts')), {name: 1 for name in originals})
            self.assertEqual({name: (repo/name).read_bytes() for name in originals}, originals)


if __name__=='__main__':
    unittest.main()

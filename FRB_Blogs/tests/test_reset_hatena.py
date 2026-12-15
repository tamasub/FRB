import copy
import json
import sys
import tempfile
import unittest
from contextlib import closing
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from article_sync import run, exclusive_lock, main
from repository import connect, apply_articles
from collector_qiita import normalize
from make_chat_zip import make_zip
import zipfile

CONFIG=json.loads((Path(__file__).resolve().parents[1]/'config'/'article_sync.json').read_text())
CONFIG.get('zenn', {})['enabled']=False
# Isolate existing service tests from the new network source.
CONFIG.get('note', {})['enabled']=False

def fixture(i):
    return normalize(dict(id=str(i), title=f'記事{i}', url=f'https://example.com/{i}', body=f'本文{i}', created_at='2026-12-01T01:00:00+09:00', updated_at='2026-12-01T01:00:00+09:00'))

class TestReset(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        self.root=Path(temp.name)/'FRB_Blogs'; self.root.mkdir()
        self.cfg=copy.deepcopy(CONFIG); self.path=self.root/self.cfg['paths']['database']
        with closing(connect(self.path)) as db:
            apply_articles(db,'qiita',[fixture(i) for i in range(141)])
            apply_articles(db,'hatena',[fixture(i) for i in range(33)])
            with db: db.execute("UPDATE articles SET category='launch', memo='人間のメモ' WHERE article_id='0'")
            self.qiita=[tuple(r) for r in db.execute("SELECT * FROM articles WHERE platform='qiita' ORDER BY id")]
            self.all=[tuple(r) for r in db.execute('SELECT * FROM articles ORDER BY id')]
    def no_network(self,*a,**kw): self.fail('reset must not collect')
    def reset(self): return run(self.cfg,self.root,'reset-hatena',collector=self.no_network,hatena_collector=self.no_network)
    def test_reset_backup_and_refetch(self):
        self.assertEqual(self.reset(),0)
        with closing(connect(self.path)) as db:
            self.assertEqual([tuple(r) for r in db.execute('SELECT * FROM articles ORDER BY id')],self.qiita)
        backups=list((self.path.parent/'backups').glob('*.db')); self.assertEqual(len(backups),1)
        with closing(connect(backups[0])) as db:
            self.assertEqual([tuple(r) for r in db.execute('SELECT * FROM articles ORDER BY id')],self.all)
        out=self.root/self.cfg['paths']['export']; self.assertNotIn('Platform: hatena',(out/'Blog_Unclassified_All.md').read_text()); self.assertNotIn('Platform: hatena',(out/'Blog_Launch_All.md').read_text())
        self.assertEqual(self.reset(),0); self.assertEqual(list((self.path.parent/'backups').glob('*.db')),backups)
        calls=[]
        def q(c,*,full,limit): calls.append(('qiita',full)); return [],False
        def h(c,*,full,limit): calls.append(('hatena',full)); return [fixture(i) for i in range(33)],True
        self.assertEqual(run(self.cfg,self.root,'daily',collector=q,hatena_collector=h),0)
        self.assertEqual(calls,[('qiita',False),('hatena',True)])
        with closing(connect(self.path)) as db: self.assertEqual(db.execute('SELECT count(*) FROM articles').fetchone()[0],174)
    def test_backup_failure_preserves_all(self):
        with patch('repository.tempfile.NamedTemporaryFile',side_effect=OSError('backup failed')):
            with self.assertRaises(OSError): self.reset()
        with closing(connect(self.path)) as db: self.assertEqual([tuple(r) for r in db.execute('SELECT * FROM articles ORDER BY id')],self.all)
    def test_lock_prevents_reset(self):
        with exclusive_lock(self.root/'database'/'article_sync.lock'):
            with self.assertRaises(OSError): self.reset()
        with closing(connect(self.path)) as db: self.assertEqual(db.execute('SELECT count(*) FROM articles').fetchone()[0],174)
    def test_cancel_before_access(self):
        with patch.object(sys,'argv',['article_sync.py','--mode','reset-hatena']), patch('builtins.input',return_value='NO'), patch('article_sync.run',side_effect=AssertionError('must not run')):
            self.assertEqual(main(),1)
    def test_credentials_and_backup_excluded_from_zip(self):
        self.reset()
        config=self.root/'config'; config.mkdir(); (config/'article_sync.json').write_text(json.dumps(self.cfg)); (config/'credentials.json').write_text('{"api_key":"secret"}')
        user=self.root.parent/'.config'/'hatena'; user.mkdir(parents=True); (user/'credentials.json').write_text('{"api_key":"secret"}')
        for include in (False,True):
            with zipfile.ZipFile(make_zip(self.root,include)) as archive:
                self.assertFalse(any('credentials' in n or 'backups/' in n for n in archive.namelist()))
                self.assertEqual('FRB_Blogs/database/frb_articles.db' in archive.namelist(),include)

if __name__=='__main__': unittest.main()

import json
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from contextlib import closing
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from collector_qiita import collect, normalize
from repository import connect, apply_articles
from markdown_exporter import export_all
from article_sync import run, exclusive_lock
from make_chat_zip import make_zip

ROOT=Path(__file__).resolve().parents[1]
CONFIG=json.loads((ROOT/'config'/'article_sync.json').read_text())
CONFIG.get('zenn', {})['enabled']=False
# Isolate existing service tests from the new network source.
CONFIG.get('note', {})['enabled']=False
# Existing Qiita-only tests do not need Hatena credentials.
CONFIG['hatena']['enabled']=False

def raw(i, body='## 見出し\n\n原文\n```js\nconst x = 1;\n```\n'):
    return dict(id=str(i),title=f'記事{i}',url=f'https://qiita.com/tamasub/items/{i}',created_at='2026-12-01T10:00:00+09:00',updated_at='2026-12-01T10:00:00+09:00',body=body,tags=[{'name':'FRB','versions':[]}],private=False)

class TestArticles(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)/'FRB_Blogs'; self.root.mkdir()
        self.db=connect(self.root/'test.db'); self.addCleanup(self.db.close)
    def row(self,i):
        return self.db.execute('SELECT * FROM articles WHERE article_id=?',(str(i),)).fetchone()
    def test_full_pagination(self):
        data=[raw(i) for i in range(141)]; calls=[]
        def fetch(u,p,s,t):
            calls.append((p,s)); return data[(p-1)*s:p*s],len(data)
        items,complete=collect(CONFIG['qiita'],full=True,fetch=fetch)
        self.assertEqual(calls,[(1,100),(2,100)])
        self.assertTrue(complete); self.assertEqual(len(items),141)
        self.assertEqual(apply_articles(self.db,'qiita',items,full=True)['inserted'],141)
        self.assertEqual(apply_articles(self.db,'qiita',items,full=True)['unchanged'],141)
    def test_daily_limit(self):
        calls=[]
        def fetch(u,p,s,t):
            calls.append((p,s)); return [raw(i) for i in range(s)],141
        items,complete=collect(CONFIG['qiita'],full=False,fetch=fetch)
        self.assertEqual(calls,[(1,50)]); self.assertEqual(len(items),50); self.assertFalse(complete)
    def test_update_preserves_category_and_memo(self):
        apply_articles(self.db,'qiita',[normalize(raw(1))])
        with self.db: self.db.execute("UPDATE articles SET category='launch',memo='人間判断' WHERE article_id='1'")
        self.assertEqual(apply_articles(self.db,'qiita',[normalize(raw(1,'変更済み'))])['updated'],1)
        self.assertEqual((self.row(1)['category'],self.row(1)['memo'],self.row(1)['body']),('launch','人間判断','変更済み'))
    def test_candidates(self):
        apply_articles(self.db,'qiita',[normalize(raw(1)),normalize(raw(2))],full=True)
        apply_articles(self.db,'qiita',[normalize(raw(1))])
        self.assertEqual(self.row(2)['is_deleted_candidate'],0)
        self.assertEqual(apply_articles(self.db,'qiita',[normalize(raw(1))],full=True)['candidates'],1)
        self.assertEqual(self.row(2)['is_deleted_candidate'],1); self.assertIn('原文',self.row(2)['body'])
        self.assertEqual(apply_articles(self.db,'qiita',[normalize(raw(2))])['restored'],1)
        self.assertEqual(self.row(2)['is_deleted_candidate'],0)
    def test_bad_pagination(self):
        def fetch(u,p,s,t): return [raw(i) for i in range(100)],141
        with self.assertRaises(ValueError): collect(CONFIG['qiita'],full=True,fetch=fetch)
        with self.assertRaises(ValueError): collect(CONFIG['qiita'],full=True,fetch=lambda *a:([raw(1)],2))
        self.assertFalse(collect(CONFIG['qiita'],full=True,fetch=lambda *a:([raw(1)],None))[1])
    def test_transaction(self):
        with self.assertRaises(ValueError): apply_articles(self.db,'qiita',[normalize(raw(1)),normalize(raw(1))])
        self.assertIsNone(self.row(1))
    def test_export_move_and_idempotence(self):
        item=normalize(raw(1)); apply_articles(self.db,'qiita',[item])
        out=self.root/'export'; mapping=CONFIG['category_filenames']
        export_all(self.db,out,mapping)
        original=(out/'Unclassified_All.md').read_text()
        self.assertIn(item['body'],original); self.assertIn('2026-12-01 10:00:00 JST',original)
        self.assertEqual(export_all(self.db,out,mapping)[1],0)
        with self.db: self.db.execute("UPDATE articles SET category='launch'")
        export_all(self.db,out,mapping)
        self.assertNotIn(item['body'],(out/'Unclassified_All.md').read_text())
        self.assertIn(item['body'],(out/'Launch_All.md').read_text())
    def test_export_deleted(self):
        apply_articles(self.db,'qiita',[normalize(raw(1))]); apply_articles(self.db,'qiita',[],full=True)
        export_all(self.db,self.root/'export',CONFIG['category_filenames'])
        self.assertIn('削除候補', (self.root/'export'/'Unclassified_All.md').read_text())
    def test_batch_initial_daily_and_failure_export(self):
        calls=[]
        def collector(c,*,full,limit): calls.append((full,limit)); return [normalize(raw(1))],full
        self.assertEqual(run(CONFIG,self.root,'daily',collector=collector),0)
        self.assertEqual(run(CONFIG,self.root,'daily',collector=collector),0)
        self.assertEqual(calls,[(True,50),(False,50)])
        with closing(connect(self.root/CONFIG['paths']['database'])) as db:
            with db: db.execute("UPDATE articles SET category='frb'")
        def failure(*a,**kw): raise OSError('test connection failure')
        self.assertEqual(run(CONFIG,self.root,'daily',collector=failure),1)
        self.assertIn('原文',(self.root/'export'/'FRB_All.md').read_text())
        self.assertEqual(run(CONFIG,self.root,'export',collector=failure),0)
    def test_lock(self):
        path=self.root/'test.lock'
        with exclusive_lock(path):
            with self.assertRaises(OSError):
                with exclusive_lock(path): pass
        with exclusive_lock(path): pass
    def test_chat_zip(self):
        (self.root/'scripts').mkdir(); (self.root/'scripts'/'x.py').write_text('pass')
        (self.root/'database').mkdir(); path=self.root/'database'/'frb_articles.db'
        with closing(connect(path)) as db: apply_articles(db,'qiita',[normalize(raw(1))])
        (self.root/'export').mkdir(); (self.root/'export'/'private.md').write_text('private')
        dest=make_zip(self.root)
        with zipfile.ZipFile(dest) as z: self.assertEqual(z.namelist(),['FRB_Blogs/scripts/x.py'])
        dest=make_zip(self.root,True)
        with zipfile.ZipFile(dest) as z:
            self.assertIn('FRB_Blogs/database/frb_articles.db',z.namelist()); self.assertNotIn('FRB_Blogs/export/private.md',z.namelist())

if __name__=='__main__': unittest.main()

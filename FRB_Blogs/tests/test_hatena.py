import copy
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from contextlib import closing
from unittest.mock import patch
from xml.etree import ElementTree as ET

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from collector_hatena import collect, ATOM, APP, HATENA, NoRedirect
from collector_qiita import normalize as qiita_normalize
from repository import connect, apply_articles
from article_sync import run
from make_chat_zip import make_zip

CONFIG=json.loads((Path(__file__).resolve().parents[1]/'config'/'article_sync.json').read_text())
CONFIG.get('zenn', {})['enabled']=False
# Isolate existing service tests from the new network source.
CONFIG.get('note', {})['enabled']=False
SOURCE=CONFIG['hatena']
BASE=f"https://blog.hatena.ne.jp/{SOURCE['username']}/{SOURCE['blog_id']}/atom/entry"
BODY='## 見出し\n\n本文 & <tag>\n\n```js\nconst x = 1;\n```\n'

def entry(i, body=BODY, mime='text/x-markdown', draft='no'):
    e=ET.Element(ATOM+'entry')
    for tag,value in [('id',f'tag:blog.hatena.ne.jp,2013:blog-test-{i}'),('title',f'はてな記事{i}'),('published','2026-12-01T01:00:00+09:00'),('updated','2026-12-01T01:00:00+09:00')]:
        ET.SubElement(e,ATOM+tag).text=value
    ET.SubElement(e,APP+'edited').text='2026-12-02T08:00:00+09:00'
    ET.SubElement(e,ATOM+'link',rel='alternate',href=f'https://{SOURCE["blog_id"]}/entry/{i}')
    ET.SubElement(e,ATOM+'content',type=mime).text=body
    ET.SubElement(e,HATENA+'formatted-content',type='text/html').text='<h2>見出し</h2><p>HTML本文</p>'
    ET.SubElement(e,ATOM+'category',term='公開タグ')
    ET.SubElement(ET.SubElement(e,APP+'control'),APP+'draft').text=draft
    return e

def feed(entries,next_url=None,feed_id='hatenablog://blog/123'):
    f=ET.Element(ATOM+'feed'); ET.SubElement(f,ATOM+'id').text=feed_id
    if next_url: ET.SubElement(f,ATOM+'link',rel='next',href=next_url)
    f.extend(entries)
    return ET.tostring(f,encoding='utf-8')

def fake_pages(entries,calls):
    pages=[entries[i:i+7] for i in range(0,len(entries),7)] or [[]]
    def fetch(url,user,key,timeout):
        calls.append(url)
        assert key=='test-key'
        i=int(url.split('?page=')[-1]) if '?page=' in url else 0
        return feed(pages[i],BASE+f'?page={i+1}' if i+1<len(pages) else None)
    return fetch

class TestHatena(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.addCleanup(self.temp.cleanup)
        self.home = Path(self.temp.name)
        self.credentials = self.home / '.config' / 'hatena' / 'credentials.json'
        self.credentials.parent.mkdir(parents=True)
        self.credentials.write_text(json.dumps({'api_key':'test-key'}), encoding='utf-8-sig')
        home = patch('credentials.Path.home', return_value=self.home); home.start(); self.addCleanup(home.stop)
        env = patch.dict(os.environ, {'FRB_HATENA_API_KEY':'stale-key'}); env.start(); self.addCleanup(env.stop)
    def test_full_pagination_and_raw(self):
        calls=[]; items,complete=collect(SOURCE,full=True,fetch=fake_pages([entry(i) for i in range(141)],calls))
        self.assertEqual((len(items),len(calls),complete),(141,21,True))
        self.assertEqual(items[0]['body'],BODY); self.assertEqual(items[0]['body_markdown'],BODY)
        self.assertEqual(items[0]['updated_at'],'2026-12-02T08:00:00+09:00')
        self.assertEqual(json.loads(items[0]['tags']),['公開タグ'])
        self.assertNotIn('test-key',items[0]['raw_data'])
    def test_daily_public_limit_skips_drafts(self):
        calls=[]; entries=[entry(900,draft='yes')]+[entry(i) for i in range(80)]
        items,complete=collect(SOURCE,full=False,limit=50,fetch=fake_pages(entries,calls))
        self.assertEqual((len(items),len(calls),complete),(50,8,False))
        self.assertEqual(items[-1]['title'],'はてな記事49')
    def test_formats(self):
        items,_=collect(SOURCE,full=True,fetch=fake_pages([entry(1,'<p>HTML</p>','text/html'),entry(2,'* 原文','text/x-hatena-syntax')],[]))
        self.assertEqual((items[0]['body_format'],items[0]['body_markdown']),('html','<p>HTML</p>'))
        self.assertEqual((items[1]['body_format'],items[1]['body'],items[1]['body_markdown']),('hatena','* 原文','<h2>見出し</h2><p>HTML本文</p>'))
    def test_empty_or_all_drafts_not_complete(self):
        for entries in ([],[entry(1,draft='yes')]):
            self.assertEqual(collect(SOURCE,full=True,fetch=fake_pages(entries,[])),([],False))
    def test_untrusted_next_not_requested(self):
        calls=[]
        def fetch(url,*args):
            calls.append(url); return feed([entry(1)],'https://evil.example/collect')
        with self.assertRaises(ValueError): collect(SOURCE,full=True,fetch=fetch)
        self.assertEqual(calls,[BASE])
        self.assertIsNone(NoRedirect().redirect_request(None,None,302,'',{},'https://evil.example'))
    def test_invalid_and_duplicate_feed(self):
        for payload in (b'<html>login</html>',feed([entry(1),entry(1)]),feed([entry(1,draft='maybe')]),feed([],BASE+'?page=1'),b'<!DOCTYPE feed [<!ENTITY x "x">]><feed/>'):
            with self.assertRaises((ValueError,ET.ParseError)): collect(SOURCE,full=True,fetch=lambda *a:payload)
    def test_no_key_no_network(self):
        self.credentials.unlink()
        with self.assertRaisesRegex(ValueError,'Credentials file missing'): collect(SOURCE,full=True,fetch=lambda *a:self.fail('network'))
    def test_invalid_key_no_network_or_secret_in_error(self):
        for raw in ('{secret-invalid', '{"api_key":""}', '[]', '{"api_key":123}'):
            self.credentials.write_text(raw, encoding='utf-8')
            with self.assertRaises(ValueError) as error:
                collect(SOURCE, full=True, fetch=lambda *a:self.fail('network'))
            self.assertNotIn('secret-invalid', str(error.exception))
            self.assertIn('credentials.json',str(error.exception))
    def test_shared_repository_and_batch(self):
        with tempfile.TemporaryDirectory() as temp:
            root=Path(temp); cfg=copy.deepcopy(CONFIG); calls=[]
            qiita=qiita_normalize(dict(id='1',title='Qiita記事',url='https://qiita.com/tamasub/items/1',body='Qiita本文',created_at='2026-12-03T01:00:00+09:00',updated_at='2026-12-03T01:00:00+09:00'))
            def q(c,*,full,limit): calls.append(('qiita',full)); return [qiita],full
            def h(c,*,full,limit): calls.append(('hatena',full)); return collect(c,full=full,limit=limit,fetch=fake_pages([entry(1),entry(2)],[]))
            path=root/cfg['paths']['database']
            with closing(connect(path)) as db:
                apply_articles(db,'qiita',[qiita]);
                with db: db.execute("UPDATE articles SET category='launch',memo='keep' WHERE platform='qiita'")
            self.assertEqual(run(cfg,root,'daily',collector=q,hatena_collector=h),0)
            self.assertEqual(calls,[('qiita',False),('hatena',True)])
            self.assertEqual(run(cfg,root,'daily',collector=q,hatena_collector=h),0)
            self.assertEqual(calls[-2:],[('qiita',False),('hatena',False)])
            with closing(connect(path)) as db:
                self.assertEqual(db.execute('SELECT count(*) FROM articles').fetchone()[0],3)
                self.assertEqual(tuple(db.execute("SELECT category,memo FROM articles WHERE platform='qiita'").fetchone()),('launch','keep'))
                with db: db.execute("UPDATE articles SET category='launch',memo='人間' WHERE platform='hatena' AND title='はてな記事1'")
            def update(c,*,full,limit): return collect(c,full=full,limit=limit,fetch=fake_pages([entry(1,'変更後の本文')],[]))
            self.assertEqual(run(cfg,root,'full',collector=q,hatena_collector=update),0)
            with closing(connect(path)) as db:
                self.assertEqual(tuple(db.execute("SELECT category,memo,body FROM articles WHERE title='はてな記事1'").fetchone()),('launch','人間','変更後の本文'))
                self.assertEqual(db.execute("SELECT is_deleted_candidate FROM articles WHERE title='はてな記事2'").fetchone()[0],1)
                self.assertEqual(db.execute("SELECT is_deleted_candidate FROM articles WHERE platform='qiita'").fetchone()[0],0)
            export=root/cfg['paths']['export']; self.assertIn('変更後の本文',(export/'Blog_Launch_All.md').read_text()); self.assertIn('Qiita本文',(export/'Blog_Launch_All.md').read_text()); self.assertIn('削除候補',(export/'Blog_Unclassified_All.md').read_text())
            def fail(*a,**kw): raise OSError('auth failure fixture')
            self.assertEqual(run(cfg,root,'daily',collector=q,hatena_collector=fail),1)
            self.assertIn('変更後の本文',(export/'Blog_Launch_All.md').read_text())
            self.assertEqual(run(cfg,root,'export',collector=fail,hatena_collector=fail),0)
            cfg['hatena']['blog_id']='other.hatenablog.com'
            self.assertEqual(run(cfg,root,'full',collector=q,hatena_collector=lambda *a,**kw:self.fail('changed blog')),1)
    def test_page_failure_no_partial_return(self):
        def fetch(url,*a):
            if url==BASE: return feed([entry(1)],BASE+'?page=1')
            raise OSError('later page failed')
        with self.assertRaises(OSError): collect(SOURCE,full=True,fetch=fetch)

if __name__=='__main__': unittest.main()

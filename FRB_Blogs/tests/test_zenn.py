import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path
from contextlib import closing
from urllib.error import HTTPError
from urllib.parse import urlsplit, parse_qs

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from collector_zenn import collect, normalize
from collector_qiita import normalize as qiita_normalize
from article_sync import run
from repository import connect, apply_articles
from public_json_http import NoRedirect

CONFIG=json.loads((ROOT/'config'/'article_sync.json').read_text())
SOURCE=CONFIG['zenn']; USER=SOURCE['username']
LIST=json.loads((ROOT/'tests/fixtures/zenn_listing_sample.json').read_text())
DETAIL=json.loads((ROOT/'tests/fixtures/zenn_detail_sample.json').read_text())['article']
BODY='<h2>見出し</h2><p>日本語の本文</p>'

def item(i, **kw):
    result=dict(id=i,slug=f'article-{i}',post_type='Article',title=f'記事{i}',path=f'/{USER}/articles/article-{i}',user={'username':USER},published_at='2026-12-01T12:00:00+09:00',body_updated_at='2026-12-02T12:00:00+09:00')
    result.update(kw); return result

def detail(entry, **kw):
    result=dict(entry,status='published',body_html=BODY,topics=[{'display_name':'FRB'}]); result.update(kw); return result

def fixture(pages, calls, overrides=None):
    def fetch(url, timeout):
        calls.append(url); u=urlsplit(url)
        if u.path=='/api/articles':
            q=parse_qs(u.query); assert q['username']==[USER] and q['order']==['latest']; p=int(q['page'][0]); return {'articles':pages[p-1],'next_page':p+1 if p<len(pages) else None,'total_count':None}
        slug=u.path.rsplit('/',1)[-1]
        entry=next(x for p in pages for x in p if x['slug']==slug)
        return {'article':detail(entry,**(overrides or {}).get(slug,{}))}
    return fetch

def scan(pages, *, full=True, limit=50, calls=None, overrides=None):
    return collect(SOURCE,full=full,limit=limit,fetch=fixture(pages,calls if calls is not None else [],overrides),sleep=lambda n:None)

class TestZenn(unittest.TestCase):
    def test_actual_response_mapping(self):
        row=normalize(DETAIL,USER,(DETAIL['id'],DETAIL['slug']))
        self.assertEqual(row['article_id'],'675375')
        self.assertEqual(row['title'],DETAIL['title'])
        self.assertEqual(row['url'],'https://zenn.dev'+DETAIL['path'])
        self.assertEqual(row['updated_at'],DETAIL['body_updated_at'])
        self.assertEqual(json.loads(row['tags']),['AI','Python','個人開発','UX','ChatGPT'])
        self.assertEqual((row['body'],row['body_markdown'],row['body_format']),(DETAIL['body_html'],DETAIL['body_html'],'html'))
        self.assertIn('<iframe',row['body']); self.assertEqual(json.loads(row['raw_data']),DETAIL)
    def test_actual_listing_and_next_page(self):
        calls=[]; pauses=[]; listing=LIST['articles']; self.assertEqual(len(listing),48)
        other=[item(1),item(2),item(3)]
        fallback=fixture([listing,other],calls)
        def fetch(url,timeout):
            if url.endswith('page=1'):
                calls.append(url); return LIST
            if url.endswith('/'+DETAIL['slug']):
                calls.append(url); return {'article':DETAIL}
            return fallback(url,timeout)
        rows,complete=collect(SOURCE,full=True,fetch=fetch,sleep=pauses.append)
        self.assertEqual((len(rows),complete,len(calls),len(pauses)),(51,False,53,52))
        self.assertTrue(all(n>=1 for n in pauses)); self.assertTrue(any(u.endswith('page=2') for u in calls))
        self.assertEqual(next(r for r in rows if r['article_id']=='675375')['body'],DETAIL['body_html'])
    def test_daily_limit_across_page(self):
        calls=[]; rows,complete=scan([[item(i) for i in range(1,49)],[item(i) for i in range(49,80)]],full=False,calls=calls)
        self.assertEqual((len(rows),complete,len(calls)),(50,False,52)); self.assertEqual(rows[-1]['article_id'],'50')
    def test_daily_reuses_only_verified_unchanged_articles(self):
        entries = [item(i) for i in range(1, 9)]
        known = {str(e['id']): dict(normalize(detail(e), USER, (e['id'], e['slug'])),
                                   is_deleted_candidate=0, has_body=1) for e in entries}
        # One unchanged, five distinct reasons to fetch, one absent cache, one candidate.
        entries[1]['body_updated_at'] = '2026-12-03T12:00:00+09:00'
        entries[2]['title'] = '改題'
        entries[3].pop('body_updated_at')
        known['5']['raw_data'] = json.dumps(detail(entries[4], body_updated_at=None))
        known['6']['has_body'] = 0
        known.pop('7')
        known['8']['is_deleted_candidate'] = 1
        calls=[]
        rows,complete=collect(SOURCE,full=False,known_articles=known,
                              fetch=fixture([entries],calls),sleep=lambda n:None)
        self.assertEqual([r['article_id'] for r in rows], list('2345678'))
        self.assertEqual(len(calls),8)
        self.assertFalse(any(u.endswith('/article-1') for u in calls))
        self.assertFalse(complete)

    def test_daily_limit_counts_reused_rows_and_full_bypasses_cache(self):
        entries=[item(i) for i in range(1, 52)]
        known={str(e['id']):dict(normalize(detail(e),USER,(e['id'],e['slug'])),
                                is_deleted_candidate=0,has_body=1) for e in entries}
        calls=[]; pauses=[]
        rows,complete=collect(SOURCE,full=False,known_articles=known,
                              fetch=fixture([entries[:48],entries[48:]],calls),sleep=pauses.append)
        self.assertEqual((rows,complete,len(calls),len(pauses)),([],False,2,1))
        calls=[]
        rows,complete=collect(SOURCE,full=True,known_articles=known,
                              fetch=fixture([entries[:2]],calls),sleep=lambda n:None)
        self.assertEqual((len(rows),complete,len(calls)),(2,False,3))

    def test_daily_cache_integration_and_failed_update(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); cfg=copy.deepcopy(CONFIG)
            for p in ('qiita','hatena','note'): cfg[p]['enabled']=False
            dbpath=root/cfg['paths']['database']
            entries=[item(1),item(2)]
            calls=[]
            def source(c, **kw):
                return collect(c,**kw,fetch=fixture([entries],calls),sleep=lambda n:None)
            self.assertEqual(run(cfg,root,'daily',zenn_collector=source),0)
            with closing(connect(dbpath)) as db:
                with db: db.execute("UPDATE articles SET category='launch',memo='人間' WHERE article_id='1'")
                before=[tuple(r) for r in db.execute('SELECT * FROM articles ORDER BY id')]
            calls.clear()
            self.assertEqual(run(cfg,root,'daily',zenn_collector=source),0)
            self.assertEqual(len(calls),1)
            with closing(connect(dbpath)) as db:
                self.assertEqual([tuple(r) for r in db.execute('SELECT * FROM articles ORDER BY id')],before)
            entries[0]['body_updated_at']='2026-12-04T12:00:00+09:00'
            entries.append(item(3))
            def failing(c, **kw):
                return collect(c,**kw,fetch=fixture([entries],calls,{'article-3':{'body_html':''}}),sleep=lambda n:None)
            self.assertEqual(run(cfg,root,'daily',zenn_collector=failing),1)
            with closing(connect(dbpath)) as db:
                self.assertEqual([tuple(r) for r in db.execute('SELECT * FROM articles ORDER BY id')],before)
            calls.clear()
            self.assertEqual(run(cfg,root,'daily',zenn_collector=source),0)
            self.assertEqual(len(calls),3)
            self.assertFalse(any(u.endswith('/article-2') for u in calls))
            with closing(connect(dbpath)) as db:
                self.assertEqual(db.execute('SELECT count(*) FROM articles').fetchone()[0],3)
                self.assertEqual(tuple(db.execute("SELECT category,memo,updated_at FROM articles WHERE article_id='1'").fetchone()),('launch','人間',entries[0]['body_updated_at']))

    def test_public_only(self):
        calls=[]; rows,_=scan([[item(1),item(2,is_suspending_private=True),item(3,suspended_by_publication=True),item(4)]],calls=calls,overrides={'article-4':{'status':'draft'}})
        self.assertEqual([r['article_id'] for r in rows],['1']); self.assertEqual(len(calls),3)
    def test_bad_detail(self):
        for bad in ({'body_html':''},{'user':{'username':'other'}},{'id':99},{'slug':'wrong'},{'path':'//other.test'},{'status':None},{'published_at':'bad'},{'topics':None}):
            with self.subTest(bad=bad),self.assertRaises(ValueError): scan([[item(1)]],overrides={'article-1':bad})
    def test_bad_pagination(self):
        with self.assertRaises(ValueError): scan([[item(1)],[item(1)]])
        for bad in ({'articles':[]},{'articles':[], 'next_page':2},{'articles':[item(1)],'next_page':1},{'articles':[item(1)],'next_page':3},{'articles':[item(1)],'next_page':'2'}):
            with self.subTest(bad=bad),self.assertRaises(ValueError): collect(SOURCE,full=True,fetch=lambda *a:bad,sleep=lambda n:None)
        self.assertEqual(scan([[]]),([],False))
    def test_http_stops_and_redirects(self):
        for code in (403,429):
            calls=[]; good=fixture([[item(1),item(2),item(3)]],calls)
            def fetch(url,timeout):
                if url.endswith('/article-2'): raise HTTPError(url,code,'blocked',{},None)
                return good(url,timeout)
            with self.assertRaises(HTTPError): collect(SOURCE,full=True,fetch=fetch,sleep=lambda n:None)
            self.assertEqual(len(calls),2)
        self.assertIsNone(NoRedirect().redirect_request(None,None,302,'',{},'https://example.com'))
    def test_batch_preserves_others_and_human_fields(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); cfg=copy.deepcopy(CONFIG); cfg['zenn']['enabled']=True
            for p in ('qiita','hatena','note'): cfg[p]['enabled']=False
            path=root/cfg['paths']['database']; q=qiita_normalize(dict(id='q',title='既存',url='https://example.com/q',body='keep',created_at='2026-12-01',updated_at='2026-12-01'))
            with closing(connect(path)) as db:
                for p in ('qiita','hatena','note'): apply_articles(db,p,[q])
                original=[tuple(r) for r in db.execute('SELECT * FROM articles ORDER BY id')]
            calls=[]
            def initial(c,*,full,limit): calls.append(full); return scan([[item(1),item(2)]],full=full)
            self.assertEqual(run(cfg,root,'daily',zenn_collector=initial),0)
            with closing(connect(path)) as db:
                with db: db.execute("UPDATE articles SET category='launch',memo='人間' WHERE platform='zenn' AND article_id='1'")
            def daily(c,*,full,limit,known_articles=None): calls.append(full); return scan([[item(1)]],full=full,overrides={'article-1':{'body_html':'<p>変更</p>'}})
            self.assertEqual(run(cfg,root,'daily',zenn_collector=daily),0); self.assertEqual(calls,[True,False])
            self.assertEqual(run(cfg,root,'full',zenn_collector=lambda *a,**kw:(daily(None,full=True,limit=50)[0],True)),0)
            with closing(connect(path)) as db:
                before=[tuple(r) for r in db.execute('SELECT * FROM articles ORDER BY id')]
                self.assertEqual(before[:3],original); self.assertEqual(len(before),5)
                self.assertEqual(tuple(db.execute("SELECT category,memo,body,is_deleted_candidate FROM articles WHERE platform='zenn' AND article_id='1'").fetchone()),('launch','人間','<p>変更</p>',0))
                self.assertEqual(db.execute('SELECT sum(is_deleted_candidate) FROM articles').fetchone()[0],0)
            def fail(c,*,full,limit,known_articles=None): return scan([[item(1),item(2)]],overrides={'article-2':{'body_html':''}})
            self.assertEqual(run(cfg,root,'daily',zenn_collector=fail),1)
            with closing(connect(path)) as db: self.assertEqual([tuple(r) for r in db.execute('SELECT * FROM articles ORDER BY id')],before)
            self.assertIn('<p>変更</p>',(root/'export'/'Blog_Launch_All.md').read_text())
            self.assertEqual(run(cfg,root,'export',zenn_collector=lambda *a,**kw:self.fail('network')),0)

if __name__=='__main__': unittest.main()

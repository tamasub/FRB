import copy
from contextlib import closing
from datetime import date
import json
from pathlib import Path
import sqlite3
import sys
import tempfile
from types import SimpleNamespace as NS
import unittest
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from ga_collector import validate_config, resolve_dates, collect_property
from ga_sync import run, replace_snapshot, DETAIL, META
from repository import connect, apply_articles
from collector_qiita import normalize
from make_chat_zip import make_zip
from article_sync import exclusive_lock

ROOT = Path(__file__).resolve().parents[1]
BASE = json.loads((ROOT/'config'/'ga_sync.json').read_text())
ARTICLES = json.loads((ROOT/'config'/'article_sync.json').read_text())


def response(request, rows, total, *, warning=False):
    return NS(dimension_headers=[NS(name=d['name']) for d in request['dimensions']],
              metric_headers=[NS(name=m['name'], type_='TYPE_INTEGER') for m in request['metrics']],
              rows=[NS(dimension_values=[NS(value=x) for x in key], metric_values=[NS(value=str(x)) for x in values]) for key, values in rows],
              row_count=total, metadata=NS(time_zone='Asia/Tokyo', currency_code='JPY', data_loss_from_other_row=warning,
              subject_to_thresholding=False, sampling_metadatas=[], empty_reason=''))


class Client:
    def __init__(self, rows, fail=None, warning=False):
        self.rows, self.fail, self.warning, self.calls = rows, fail, warning, []
    def run_report(self, *, request, timeout, retry):
        self.calls.append(request)
        pid = request['property'].split('/')[-1]
        if pid == self.fail: raise OSError('simulated failure')
        items = self.rows[pid]
        offset, limit = request['offset'], request['limit']
        return response(request, items[offset:offset+limit], len(items), warning=self.warning)


class TestGA(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)/'FRB_Blogs'; self.root.mkdir()
        self.path = self.root/ARTICLES['paths']['database']
        self.cfg = copy.deepcopy(BASE); self.cfg['page_size'] = 1
        self.ids = [p['property_id'] for p in self.cfg['properties']]
        self.data = {self.ids[0]: [(('qiita.com','/a','日本語タイトル','Japan','Hyogo','Akashi','google','organic'), (4, 2.5)), (('qiita.com','/b','記事B','Japan','Tokyo','Chuo City','t.co','referral'), (3, 10))], self.ids[1]: [(('zenn.dev','/c','記事C','Japan','Osaka','Osaka','google','organic'), (2, 5))]}
        with closing(connect(self.path)) as db:
            apply_articles(db,'qiita',[normalize(dict(id='a',title='保存対象',url='https://qiita.com/tamasub/items/a',created_at='2026-12-01T10:00:00+09:00',updated_at='2026-12-01T10:00:00+09:00',body='本文',tags=[],private=False))])
            with db: db.execute("UPDATE articles SET category='研究',memo='手動設定'")
        self.original = self.query('SELECT * FROM articles')
    def query(self, sql):
        with closing(sqlite3.connect(self.path)) as db: return db.execute(sql).fetchall()
    def sync(self, client=None, config=None):
        return run(config or self.cfg, ARTICLES, self.root, client or Client(self.data), start='2026-11-06', end='2026-12-05')
    def snapshot(self):
        return self.query(f'SELECT * FROM {DETAIL} ORDER BY property_id,pagePath'), self.query(f'SELECT * FROM {META}')
    def test_all_properties_pages_and_types(self):
        client = Client(self.data, warning=True)
        self.assertEqual(self.sync(client), 3)
        self.assertEqual([r['offset'] for r in client.calls], [0,1,0])
        self.assertEqual(len(client.calls[0]['order_bys']), 8)
        self.assertEqual(self.query(f'SELECT sum(screenPageViews),sum(userEngagementDuration) FROM {DETAIL}'), [(9,17.5)])
        self.assertEqual(self.query(f'SELECT typeof(screenPageViews),typeof(userEngagementDuration) FROM {DETAIL} LIMIT 1'), [('integer','real')])
        self.assertEqual(self.query('SELECT * FROM articles'),self.original)
        meta = self.query(f'SELECT start_date,end_date,row_count,reports_json FROM {META}')[0]
        self.assertEqual(meta[:3], ('2026-11-06','2026-12-05',3))
        self.assertTrue(json.loads(meta[3])[0]['pages'][0]['data_loss_from_other_row'])
    def test_replace_not_append_and_empty_valid(self):
        self.sync(); self.data[self.ids[0]]=[]; self.data[self.ids[1]]=[]
        self.assertEqual(self.sync(),0)
        self.assertEqual(self.query(f'SELECT count(*) FROM {DETAIL}'),[(0,)])
        self.assertEqual(self.query(f'SELECT row_count FROM {META}'),[(0,)])
        self.assertEqual(self.query('SELECT * FROM articles'),self.original)
    def test_second_property_failure_preserves_db_bytes(self):
        self.sync(); before=self.path.read_bytes()
        with self.assertRaises(OSError): self.sync(Client(self.data,fail=self.ids[1]))
        self.assertEqual(self.path.read_bytes(),before)
    def test_sql_failure_rolls_back_ddl_rows_meta(self):
        self.sync(); before=self.snapshot()
        with closing(sqlite3.connect(self.path)) as db:
            with self.assertRaises(sqlite3.IntegrityError):
                row=before[0][0]; replace_snapshot(db,self.cfg,'2026-11-01','2026-11-02',[row,row],[])
        self.assertEqual(self.snapshot(),before)
        self.assertEqual(self.query('SELECT * FROM articles'),self.original)
    def test_duplicate_dimensions_and_incomplete_page(self):
        self.sync(); before=self.snapshot()
        self.data[self.ids[0]] *= 2
        with self.assertRaises(ValueError): self.sync()
        self.assertEqual(self.snapshot(),before)
        class Bad:
            def run_report(self,*,request,**kwargs): return response(request,[],1)
        with self.assertRaises(ValueError): self.sync(Bad())
        self.assertEqual(self.snapshot(),before)
    def test_row_count_change_and_header_mismatch(self):
        self.sync(); before=self.snapshot(); data=self.data
        class BadCount(Client):
            def run_report(self,**kw):
                r=super().run_report(**kw)
                if kw['request']['offset']: r.row_count+=1
                return r
        class BadHeader(Client):
            def run_report(self,**kw):
                r=super().run_report(**kw); r.dimension_headers[0].name='wrong'; return r
        for bad in (BadCount(data),BadHeader(data)):
            with self.assertRaises(ValueError): self.sync(bad)
            self.assertEqual(self.snapshot(),before)
    def test_definition_changes_columns(self):
        self.sync(); cfg=copy.deepcopy(self.cfg); cfg['dimensions']=['country']; cfg['metrics']=[{'name':'screenPageViews','type':'integer'}]
        client=Client({p:[(('Japan',),(9,))] for p in self.ids})
        self.sync(client,cfg)
        self.assertEqual([x[1] for x in self.query(f'PRAGMA table_info({DETAIL})')],['service','property_id','country','screenPageViews'])
        self.assertEqual(self.query('SELECT * FROM articles'),self.original)
    def test_invalid_definition_and_dates(self):
        cfg=copy.deepcopy(self.cfg); cfg['dimensions'].append('Service')
        with self.assertRaises(ValueError): validate_config(cfg)
        self.assertEqual(resolve_dates(self.cfg,today=date(2026,12,6)),('2026-11-06','2026-12-05'))
        for a,b in [('2026-12-05','2026-11-06'),('2026-11-06',None),('2026-2-1','2026-02-02')]:
            with self.assertRaises(ValueError): resolve_dates(self.cfg,a,b,today=date(2026,12,6))
    def test_missing_db_and_shared_lock(self):
        with exclusive_lock(self.root/'database'/'article_sync.lock'):
            with self.assertRaises(OSError): self.sync()
        self.path.unlink()
        with self.assertRaises(sqlite3.OperationalError): self.sync()
        self.assertFalse(self.path.exists())
    def test_invalid_metric_preserves_snapshot(self):
        self.sync(); before=self.snapshot(); key,_=self.data[self.ids[0]][0]
        self.data[self.ids[0]][0]=(key,('not-a-number',2))
        with self.assertRaises(ValueError): self.sync()
        self.assertEqual(self.snapshot(),before)
    def test_share_zip_public_config_only(self):
        folder=self.root/'config'; folder.mkdir()
        for f in ['article_sync.json','ga_sync.json','client_secret.json']: (folder/f).write_text('{}')
        (folder/'nested').mkdir(); (folder/'nested'/'ga_sync.json').write_text('{}')
        with zipfile.ZipFile(make_zip(self.root)) as z:
            self.assertEqual(set(z.namelist()),{'FRB_Blogs/config/article_sync.json','FRB_Blogs/config/ga_sync.json'})

if __name__=='__main__': unittest.main()

import unittest
from copy import deepcopy
from qiita_operations import QiitaOperations, QiitaAPI, payload
from runtime import execute
from run import read, report


def article(id, names):
    return {'id': id, 'title': 'FRB', 'body': 'FRB', 'private': False, 'slide': False,
            'organization_url_name': None, 'updated_at': 'original', 'user': {'id': 'test'},
            'tags': [{'name': name, 'versions': ['1']} for name in names]}


class FakeAPI:
    def __init__(self, rows):
        self.rows = {a['id']: deepcopy(a) for a in rows}
        self.calls = []
        self.fail = False
        self.corrupt = False

    def request(self, method, path, data=None):
        self.calls.append((method, path, deepcopy(data)))
        a = self.rows[path.split('/')[-1]]
        if method == 'PATCH':
            if self.fail:
                raise RuntimeError('fake failure')
            a.update(deepcopy(data))
            a['updated_at'] = 'changed'
            if self.corrupt:
                a['body'] = 'wrong'
        return deepcopy(a), {}


class QiitaTest(unittest.TestCase):
    def setUp(self):
        self.rows = [article('001', ['FRB', 'ESP32']), article('002', ['FRB']), article('003', ['FRB研究所']), article('004', ['FRB', 'FRB研究所'])]
        self.api = FakeAPI(self.rows)
        self.journal = []
        self.ops = QiitaOperations(self.api, self.rows, 'test', self.journal.append)

    def run_flow(self):
        return execute(read('logos_def.json'), read('logos_data.json'), self.ops.executors())

    def test_preview_no_network_and_duplicate_skip(self):
        r = self.run_flow()
        self.assertEqual([x['status'] for x in r['results']], ['PLANNED', 'PLANNED', 'SKIPPED'])
        self.assertEqual(self.api.calls, [])
        self.assertIn('更新予定: 2件', report(r, 'Qiita実データ'))
        self.assertEqual(r['before'], self.rows)

    def test_real_flow_one_patch_per_changed_article_and_preserves_fields(self):
        self.ops.apply = True
        r = self.run_flow()
        self.assertEqual([x['status'] for x in r['results']], ['UPDATED', 'UPDATED', 'SKIPPED'])
        patches = [x for x in self.api.calls if x[0] == 'PATCH']
        self.assertEqual(len(patches), 2)
        self.assertEqual(patches[0][2], payload(r['after'][0]))
        self.assertEqual(patches[0][2]['body'], 'FRB')
        self.assertEqual(patches[0][2]['tags'][0]['versions'], ['1'])
        self.assertEqual([x[0] for x in self.api.calls], ['GET', 'PATCH', 'GET'] * 2)
        self.assertIn('更新成功（再取得確認済み）: 2件', report(r, 'Qiita実データ'))
        self.assertEqual(self.journal[0]['status'], 'PATCH_START')

    def test_single_limit(self):
        self.ops.apply, self.ops.limit = True, 1
        self.assertEqual([r['status'] for r in self.run_flow()['results']], ['UPDATED', 'NOT_RUN', 'SKIPPED'])

    def test_concurrent_change(self):
        self.ops.apply = True
        self.api.rows['001']['body'] = 'edited'
        self.assertEqual(self.run_flow()['results'][0]['status'], 'SKIPPED')
        self.assertFalse(any(c[0] == 'PATCH' and c[1] == 'items/001' for c in self.api.calls))

    def test_patch_error_stops_remaining(self):
        self.ops.apply = self.api.fail = True
        self.assertEqual([r['status'] for r in self.run_flow()['results']], ['UNVERIFIED', 'NOT_RUN', 'SKIPPED'])
        self.assertEqual(len([x for x in self.api.calls if x[0] == 'PATCH']), 1)

    def test_readback_mismatch_stops_remaining(self):
        self.ops.apply = self.api.corrupt = True
        self.assertEqual([r['status'] for r in self.run_flow()['results']], ['UNVERIFIED', 'NOT_RUN', 'SKIPPED'])

    def test_pagination(self):
        api = QiitaAPI('fake')
        pages = iter([([{'id': str(i)} for i in range(100)], {'Total-Count': '101'}), ([{'id': '100'}], {'Total-Count': '101'})])
        api.request = lambda *args: next(pages)
        self.assertEqual(len(api.articles()), 101)

    def test_campaign_and_non_tag_changes_skipped(self):
        from qiita_operations import guard
        a = deepcopy(self.rows[0]); b = deepcopy(a); b['tags'][0]['name'] = 'FRB研究所'
        a['posting_campaign_uuid'] = 'campaign'
        self.assertIn('キャンペーン', guard(a, b))
        b['body'] = 'changed'
        self.assertIn('タグ以外', guard(a, b))

if __name__ == '__main__':
    unittest.main()

import unittest
from operations import EXECUTORS
from run import read, report
from runtime import execute


class ReportTest(unittest.TestCase):
    def setUp(self):
        self.defs = read('logos_def.json')
        self.flow = read('logos_data.json')

    def test_tag_log(self):
        r = execute(self.defs, self.flow, EXECUTORS)
        text = report(r)
        self.assertIn('## 全記事\n個別プログラム: get_articles\n呼び出し: 1回\n取得結果: 4件', text)
        self.assertEqual(text.count('$[*].tags[*].name'), 1)
        self.assertIn('## タグ\n操作対象を設定: `$[*].tags[*].name`', text)
        self.assertIn('## 値置換(FRB → FRB研究所)\n操作対象: 6件\n個別プログラム: replace_value\n呼び出し: 6回\n変更: 2件', text)
        self.assertIn('## 記事更新\n操作対象: 4件\n個別プログラム: update_article\n呼び出し: 2回\n更新成功: 2件 (模擬)\n更新不要: 2件', text)
        self.assertIn('- `$[0].tags[1].name` : ESP32 (変更なし)', text)
        self.assertIn('- `$[2]` 記事 003 : 更新不要', text)

    def test_title_log_and_no_changes(self):
        self.flow['steps'][3]['ref'] = 'title'
        text = report(execute(self.defs, self.flow, EXECUTORS))
        self.assertIn('操作対象: 4件\n個別プログラム: replace_value\n呼び出し: 4回\n変更: 1件', text)
        self.flow['steps'][4]['params']['from'] = 'not found'
        text = report(execute(self.defs, self.flow, EXECUTORS))
        self.assertIn('個別プログラム: update_article\n呼び出し: 0回\n更新成功: 0件 (模擬)\n更新不要: 4件', text)

    def test_empty_selection(self):
        executors = dict(EXECUTORS, get_articles=lambda value, params: [])
        text = report(execute(self.defs, self.flow, executors))
        self.assertIn('操作対象: 0件\n個別プログラム: replace_value\n呼び出し: 0回\n変更: 0件', text)
        self.assertIn('操作対象: 0件\n個別プログラム: update_article\n呼び出し: 0回\n更新成功: 0件 (模擬)\n更新不要: 0件', text)


if __name__ == '__main__':
    unittest.main()

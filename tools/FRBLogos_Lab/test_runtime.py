import copy
import unittest
from operations import EXECUTORS
from run import read
from runtime import execute, expand


class RuntimeTest(unittest.TestCase):
    def setUp(self):
        self.defs = read("logos_def.json")
        self.flow = read("logos_data.json")

    def test_nested_replace_and_preserve(self):
        r = execute(self.defs, self.flow, EXECUTORS)
        expected = copy.deepcopy(read("articles.json"))
        expected[0]["tags"][0]["name"] = "FRB研究所"
        expected[1]["tags"][1]["name"] = "FRB研究所"
        self.assertEqual(r["after"], expected)
        self.assertEqual(r["before"], read("articles.json"))
        self.assertEqual(len(r["trace"][4]["calls"]), 6)

    def test_runtime_calls_update_one_article_at_a_time(self):
        calls = []
        def spy(article, params):
            calls.append(article)
            return EXECUTORS["update_article"](article, params)
        r = execute(self.defs, self.flow, dict(EXECUTORS, update_article=spy))
        self.assertEqual([a["id"] for a in calls], ["001", "002"])
        self.assertEqual([a["id"] for a in r["results"]], ["001", "002"])
        self.assertEqual([c["action"] for c in r["trace"][-1]["calls"]], ["collect", "collect", "skip", "skip"])

    def test_same_executor_different_selection(self):
        self.flow["steps"][3]["ref"] = "title"
        r = execute(self.defs, self.flow, EXECUTORS)
        expected = read("articles.json")
        expected[0]["title"] = "FRB研究所"
        self.assertEqual(r["after"], expected)
        self.assertEqual([a["id"] for a in r["results"]], ["001"])

    def test_no_changes_no_update(self):
        self.flow["steps"][4]["params"]["from"] = "not found"
        r = execute(self.defs, self.flow, EXECUTORS)
        self.assertEqual(r["before"], r["after"])
        self.assertEqual(r["results"], [])

    def test_empty_array_and_missing_field(self):
        self.assertEqual(list(expand([], ["*", "tags", "*", "name"])), [])
        with self.assertRaises(ValueError):
            list(expand([{}], ["*", "tags", "*", "name"]))

    def test_invalid_connection(self):
        self.flow["steps"][3]["ref"] = "value_replace"
        with self.assertRaises(ValueError):
            execute(self.defs, self.flow, EXECUTORS)

    def test_preview_without_update(self):
        self.flow["steps"].pop()
        def forbidden(*args):
            self.fail("Update must not be called")
        r = execute(self.defs, self.flow, dict(EXECUTORS, update_article=forbidden))
        self.assertNotEqual(r["before"], r["after"])
        self.assertEqual(r["results"], [])


if __name__ == "__main__":
    unittest.main()

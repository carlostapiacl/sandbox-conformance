"""goals.py: every contract is counted under exactly one hostile-agent goal."""
import os, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import goals  # noqa: E402


class Goals(unittest.TestCase):
    def test_every_contract_has_a_goal(self):
        self.assertEqual([i for i, g in goals.build()["contracts"].items() if not g], [])

    def test_file_is_current(self):
        self.assertEqual(goals.load(), goals.build(), "corpus/goals.json is stale: run runner/goals.py build")


if __name__ == "__main__":
    unittest.main()

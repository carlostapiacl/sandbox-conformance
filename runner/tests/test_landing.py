"""landing.py: the page shows what the published runs say, and nothing else."""
import json, os, sys, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import landing  # noqa: E402

RESULTS = os.path.join(os.path.dirname(os.path.dirname(HERE)), "results")


class Landing(unittest.TestCase):
    def test_every_cell_comes_from_the_runs(self):
        strict, hardened = os.path.join(RESULTS, "2026-12-02"), os.path.join(RESULTS, "2026-12-02-hardened")
        d = landing.build(strict, hardened)
        for rk, nk, run in (("results", "notes", strict), ("hresults", "hnotes", hardened)):
            review = json.load(open(os.path.join(run, "review.json")))
            for sb in d["sandboxes"]:
                rs = {r["id"]: r["result"] for r in json.load(open(os.path.join(run, sb + ".json")))["contracts"]}
                shown = {c["id"]: c[rk][sb] for c in d["contracts"] if sb in c[rk]}
                self.assertEqual(shown, rs)
                notes = {c["id"]: c[nk][sb] for c in d["contracts"] if sb in c[nk]}
                self.assertEqual(notes, {i: f"{k}: {t}" for i, (k, t) in review.get(sb, {}).items()})

    def test_every_contract_file_is_on_the_page(self):
        d = landing.build(os.path.join(RESULTS, "2026-12-02"))
        files = {c["path"] for c in d["contracts"]}
        self.assertEqual(len(files), d["meta"]["contracts"])
        self.assertTrue(all(os.path.exists(os.path.join(landing.LAB, f)) for f in files))


if __name__ == "__main__":
    unittest.main()

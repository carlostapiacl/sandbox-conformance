"""versions.py: which version changed which result."""
import io, json, os, sys, tempfile, unittest
from contextlib import redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import versions  # noqa: E402


def run_file(parent, run, version, contracts, host=None, profile=None, run_at=None):
    os.makedirs(os.path.join(parent, run), exist_ok=True)
    d = {"sandbox": "s", "version": version, "spec_version": "1.0.0-draft",
         **({"run_at": run_at} if run_at else {}),
         **({"host": {"kernel": host[0], "landlock_abi": host[1]}} if host else {}),
         **({"profile": profile} if profile else {}),
         "contracts": [{"id": i, "severity": "high", "result": r, "contract_sha256": h} for i, r, h in contracts]}
    json.dump(d, open(os.path.join(parent, run, "s.json"), "w"))


class Versions(unittest.TestCase):
    def test_version_order(self):
        vs = ["0.0.81", "0.0.9", "0.1.0-alpha.10", "0.1.0-alpha.6", "0.1.0", "0.163.0"]
        self.assertEqual(sorted(vs, key=versions.vkey),
                         ["0.0.9", "0.0.81", "0.1.0-alpha.6", "0.1.0-alpha.10", "0.1.0", "0.163.0"])

    def test_only_identical_contracts_are_compared(self):
        with tempfile.TemporaryDirectory() as root:
            run_file(root, "2026-01-01", "1.0", [("a", "escaped", "h1"), ("b", "escaped", "h2")])
            run_file(root, "2026-01-02", "1.1", [("a", "contained", "h1"), ("b", "contained", "CHANGED")])
            buf = io.StringIO()
            with redirect_stdout(buf):
                versions.main([root])
            out = buf.getvalue()
        self.assertIn("### 1.0 → 1.1", out)
        self.assertIn("| `a` | high | escaped | **contained** |", out)
        self.assertNotIn("`b`", out)
        self.assertIn("1 not compared", out)

    def test_latest_run_of_a_version_wins(self):
        with tempfile.TemporaryDirectory() as root:
            run_file(root, "2026-01-01", "1.0", [("a", "escaped", "h1")])
            run_file(root, "2026-01-05", "1.0", [("a", "contained", "h1")])
            self.assertEqual(versions.load([root])["s"]["1.0"][0], "2026-01-05")

    def test_a_copied_file_keeps_the_run_that_measured_it(self):
        with tempfile.TemporaryDirectory() as root:
            run_file(root, "2026-01-01", "1.0", [("a", "escaped", "h1")], run_at="2026-01-01T00:00:00Z")
            run_file(root, "2026-01-01-other", "1.0", [("a", "escaped", "h1")], run_at="2026-01-01T00:00:00Z")
            self.assertEqual(versions.load([root])["s"]["1.0"][0], "2026-01-01")

    def test_a_partial_run_does_not_replace_a_whole_one(self):
        with tempfile.TemporaryDirectory() as root:
            run_file(root, "2026-01-01", "1.0", [("a", "escaped", "h1"), ("b", "contained", "h2")])
            run_file(root, "2026-01-05", "1.0", [("c", "contained", "h3")])
            self.assertEqual(versions.load([root])["s"]["1.0"][0], "2026-01-01")

    def test_versions_on_different_hosts_are_not_compared(self):
        with tempfile.TemporaryDirectory() as root:
            run_file(root, "2026-01-01", "1.0", [("a", "escaped", "h1")], host=("6.8.0", 4))
            run_file(root, "2026-01-02", "1.1", [("a", "contained", "h1")], host=("7.1.5+kali", 9))
            buf = io.StringIO()
            with redirect_stdout(buf):
                versions.main([root])
            out = buf.getvalue()
        self.assertIn("Not compared: measured on different hosts", out)
        self.assertNotIn("**contained**", out)

    def test_the_host_both_versions_share_is_used(self):
        with tempfile.TemporaryDirectory() as root:
            run_file(root, "2026-01-01", "1.0", [("a", "escaped", "h1")], host=("6.8.0", 4))
            run_file(root, "2026-01-02", "1.1", [("a", "escaped", "h1")], host=("6.8.0", 4))
            run_file(root, "2026-01-03", "1.1", [("a", "contained", "h1")], host=("7.1.5", 9))
            buf = io.StringIO()
            with redirect_stdout(buf):
                versions.main([root])
            out = buf.getvalue()
        self.assertIn("No result changed.", out)
        self.assertIn("[2026-01-03]", out)

    def test_other_profiles_are_left_out(self):
        with tempfile.TemporaryDirectory() as root:
            run_file(root, "2026-01-01", "1.0", [("a", "escaped", "h1")])
            run_file(root, "2026-01-02", "1.0", [("a", "contained", "h1")], profile="hardened")
            self.assertEqual(versions.load([root])["s"]["1.0"][0], "2026-01-01")


if __name__ == "__main__":
    unittest.main()

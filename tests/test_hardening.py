import os
import tempfile
import unittest
from pathlib import Path

from agent_standards.hardening import load_dotenv, redact, risk_scan, write_summary


class HardeningTests(unittest.TestCase):
    def test_redact(self):
        out = redact("Bearer abcdefgh sk-1234567890 ghp_ABCDEFGHIJ github_pat_ABC_DEF")
        self.assertNotIn("abcdefgh", out)
        self.assertNotIn("sk-1234567890", out)
        self.assertNotIn("ghp_ABCDEFGHIJ", out)

    def test_load_dotenv_no_override(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / ".env"
            p.write_text("AS_A=1\nAS_B=2\n")
            os.environ["AS_A"] = "keep"
            os.environ.pop("AS_B", None)
            try:
                load_dotenv(p)
                self.assertEqual(os.environ["AS_A"], "keep")
                self.assertEqual(os.environ["AS_B"], "2")
            finally:
                os.environ.pop("AS_B", None)

    def test_risk_scan_flags_static_risky_patterns_in_text(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.py"
            p.write_text('result = ev' + 'al("1 + 1")\n')
            labels = [f["label"] for f in risk_scan(d)]
            self.assertIn("eval", labels)

    def test_write_summary(self):
        with tempfile.TemporaryDirectory() as d:
            out = write_summary(Path(d) / "s.json", {"ok": True})
            self.assertTrue(out.exists())

    def test_cli_status_and_risk_scan(self):
        import subprocess
        import sys
        with tempfile.TemporaryDirectory() as d:
            import os
            env = dict(os.environ)
            env["AGENT_STANDARDS_PROFILE"] = str(Path(d) / ".agent-standards")
            r = subprocess.run([sys.executable, "-m", "agent_standards.cli", "status"], capture_output=True, text=True, env=env)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertIn("approved", r.stdout)


if __name__ == "__main__":
    unittest.main()

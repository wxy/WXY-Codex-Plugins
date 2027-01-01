import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "plugins/chrome-store-seo/skills/chrome-store-seo"


class ChromeStore(unittest.TestCase):
    def run_check(self, manifest, locales=None, status=0):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            (base / "manifest.json").write_text(json.dumps(manifest))
            for code, msg in (locales or {}).items():
                folder = base / "_locales" / code
                folder.mkdir(parents=True)
                (folder / "messages.json").write_text(json.dumps(msg))
            p = subprocess.run([sys.executable, str(SKILL / "scripts/check_listing.py"), tmp],
                               text=True, capture_output=True)
            self.assertEqual(p.returncode, status, p.stderr)
            return json.loads(p.stdout) if p.stdout else None

    def test_marketplace(self):
        catalog = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
        self.assertEqual([r["source"]["path"] for r in catalog["plugins"]
                          if r["name"] == "chrome-store-seo"], ["./plugins/chrome-store-seo"])
        self.assertIn("allow_implicit_invocation: true", (SKILL / "agents/openai.yaml").read_text())

    def test_limits(self):
        self.run_check(dict(name="a"*75, description="b"*132))
        row = self.run_check(dict(name="a"*76, description="b"*133), status=1)[0]
        self.assertEqual(len(row["errors"]), 2)

    def test_translation(self):
        m = dict(name="__MSG_NAME__", description="Sample", default_locale="en")
        result = self.run_check(m, {"en": {"name": {"message": "Sample"}},
                                    "zh_CN": {"Name": {"message": "图表"}}, "fr": {}})
        self.assertEqual(result[2]["name_chars"], 2)
        self.assertTrue(result[1]["review"])
        self.assertNotIn("name_chars", result[1])
        self.run_check(m, {"en": {"name": {"message": "a"*76}}}, status=1)

    def test_bad_default(self):
        self.run_check(dict(name="Sample", description="Demo", default_locale="en"),
                       {"fr": {}}, status=1)
        self.run_check(dict(name="__MSG_NAME__", description="Demo"), status=1)

    def test_summary(self):
        self.assertTrue(self.run_check(dict(name="Example", description="a,b,c,d,e"))[0]["review"])

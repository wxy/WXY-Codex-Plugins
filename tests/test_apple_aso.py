import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "plugins/apple-aso/skills/apple-aso"


class AppleASO(unittest.TestCase):
    def run_rows(self, *updates, status=0):
        rows = [dict({"locale": "en-US", "name": "Trail Notebook",
                      "subtitle": "Save hikes offline", "keywords": "route,night sky"}, **d)
                for d in updates]
        proc = subprocess.run([sys.executable, str(SKILL / "scripts/audit.py")],
                              input=json.dumps(rows), text=True, capture_output=True)
        self.assertEqual(proc.returncode, status, proc.stderr)
        return json.loads(proc.stdout)

    def test_marketplace(self):
        catalog = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
        self.assertEqual([r["source"]["path"] for r in catalog["plugins"]
                          if r["name"] == "apple-aso"], ["./plugins/apple-aso"])
        self.assertIn("allow_implicit_invocation: true", (SKILL / "agents/openai.yaml").read_text())

    def test_distinct_english(self):
        for locales in (["en-US", "en-GB"], ["en-GB", "en-US"]):
            result = self.run_rows(*[dict(locale=s) for s in locales])
            self.assertEqual([r["locale"] for r in result], locales)
            self.assertFalse(any(r["review"] for r in result))

    def test_collisions(self):
        a, b, c = self.run_rows({}, {"locale": "EN_us"}, {"locale": "en"}, status=1)
        self.assertTrue(b["errors"] and c["errors"])

    def test_bytes(self):
        r = self.run_rows({"locale": "zh-Hans", "keywords": "字"*32+"a"*8})[0]
        self.assertEqual((r["keyword_chars"], r["keyword_bytes"]), (40, 104))
        self.assertTrue(r["review"])

    def test_boundaries(self):
        self.run_rows(dict(name="a"*30, subtitle="b"*30, keywords="c"*100))
        r = self.run_rows(dict(name="a"*31, subtitle="b"*31, keywords="c"*101), status=1)[0]
        self.assertEqual(len(r["errors"]), 3)

    def test_terms(self):
        r = self.run_rows({"keywords": "Trail, offline,route,routes,APP,free,route,"}, status=1)[0]
        self.assertIn("repeated: trail", r["review"])
        self.assertIn("repeated: offline", r["review"])
        self.assertIn("possible plural: routes", r["review"])
        self.assertIn("empty keyword", r["errors"])

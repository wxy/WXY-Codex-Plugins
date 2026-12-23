from __future__ import annotations

import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/inkerk-3d-cutaway-explainer"


class CutawayExplainerPackagingTests(unittest.TestCase):
    def test_marketplace_resolves_plugin_manifest(self) -> None:
        catalog = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
        entries = [entry for entry in catalog["plugins"] if entry["name"] == PLUGIN.name]
        self.assertEqual(len(entries), 1)
        source = entries[0]["source"]
        self.assertEqual(source["source"], "local")
        self.assertEqual((ROOT / source["path"]).resolve(), PLUGIN.resolve())
        manifest = json.loads((PLUGIN / ".codex-plugin/plugin.json").read_text())
        self.assertEqual(manifest["name"], entries[0]["name"])

    def test_manifest_discovers_the_complete_skill(self) -> None:
        manifest = json.loads((PLUGIN / ".codex-plugin/plugin.json").read_text())
        skills_root = (PLUGIN / manifest["skills"]).resolve()
        self.assertTrue(skills_root.is_relative_to(PLUGIN.resolve()))
        skills = list(skills_root.glob("*/SKILL.md"))
        self.assertEqual(len(skills), 1)
        self.assertEqual(skills[0].parent.name, PLUGIN.name)
        self.assertTrue((skills[0].parent / "agents/openai.yaml").is_file())
        self.assertEqual(manifest["version"], "0.1.1")

    def test_package_has_no_executable_components(self) -> None:
        files = {str(path.relative_to(PLUGIN)) for path in PLUGIN.rglob("*") if path.is_file()}
        self.assertEqual(files, {
            ".codex-plugin/plugin.json",
            "README.md",
            "skills/inkerk-3d-cutaway-explainer/SKILL.md",
            "skills/inkerk-3d-cutaway-explainer/agents/openai.yaml",
            "skills/inkerk-3d-cutaway-explainer/references/production.md",
        })
        manifest = json.loads((PLUGIN / ".codex-plugin/plugin.json").read_text())
        self.assertFalse({"hooks", "mcpServers", "apps"}.intersection(manifest))


    def test_skill_links_to_included_reference(self) -> None:
        root = PLUGIN / "skills" / PLUGIN.name
        skill = (root / "SKILL.md").read_text()
        self.assertTrue(skill.startswith(f"---\nname: {PLUGIN.name}\ndescription: "))
        self.assertIn("](references/production.md)", skill)
        self.assertTrue((root / "references/production.md").is_file())

    def test_skill_requires_style_approval_before_full_production(self) -> None:
        root = PLUGIN / "skills" / PLUGIN.name
        skill = (root / "SKILL.md").read_text()
        reference = (root / "references/production.md").read_text()
        for expected in ("用户明确确认一种风格再继续", "授权直接制作", "默认规划五个视觉锚点",
                         "真实 3D 模型", "不能代替默认成片", "复查后才整片渲染"):
            self.assertIn(expected, skill)
        for expected in ("MeshPhysicalMaterial", "RoomEnvironment", "n / fps", "独立复核原理"):
            self.assertIn(expected, reference)


    def test_default_engine_requires_explicit_opt_in_for_alternatives(self) -> None:
        root = PLUGIN / "skills" / PLUGIN.name
        skill = (root / "SKILL.md").read_text()
        reference = (root / "references/production.md").read_text()
        manifest = json.loads((PLUGIN / ".codex-plugin/plugin.json").read_text())
        self.assertIn("Three.js", manifest["description"])
        engine_policy = skill.split("## 预览再导出", 1)[1]
        self.assertRegex(engine_policy, r"默认且优先使用 Three\.js[^。]*。")
        self.assertIn("用户未明确另选引擎时，不使用、不安装 Blender", engine_policy)
        self.assertIn("其他 3D 引擎也须用户明确选择", engine_policy)
        self.assertIn("默认 Three.js 由本地 HTTP 服务", reference)
        self.assertIn("只有用户明确另选引擎时才使用", reference)
        self.assertIn("默认 Three.js 源工程在无 Blender 环境也可运行", reference)
        self.assertIn("交付可复现源工程", engine_policy)
        self.assertNotIn("按项目选 Blender、Three.js", skill)


class MigratedSkillPackagingTests(unittest.TestCase):
    def test_catalog_resolves_all_new_skills_and_their_supporting_files(self):
        import re

        catalog = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
        for name in ("visual-brief-workflow", "inkerk-illustration", "reduce-rework",
                     "writing-techniques", "tech-topic-research"):
            with self.subTest(name=name):
                entries = [entry for entry in catalog["plugins"] if entry["name"] == name]
                self.assertEqual(len(entries), 1)
                package = ROOT / entries[0]["source"]["path"]
                self.assertEqual(package.resolve(), (ROOT / "plugins" / name).resolve())
                manifest = json.loads((package / ".codex-plugin/plugin.json").read_text())
                self.assertEqual(manifest["name"], name)
                self.assertFalse({"hooks", "mcpServers", "apps"}.intersection(manifest))
                skill = package / manifest["skills"] / name
                self.assertTrue((skill / "agents/openai.yaml").is_file())
                for md in skill.rglob("*.md"):
                    for ref in re.findall(r"\]\(((?:references|assets)/[^)]+)\)", md.read_text()):
                        self.assertTrue((md.parent / ref).is_file(), ref)

    def test_reconstructed_palette_matches_all_50_reference_colors(self):
        import re

        skill = ROOT / "plugins/inkerk-illustration/skills/inkerk-illustration"
        guide = (skill / "references/light-and-color.md").read_text()
        rows = re.findall(r"^\| \d\d .*", guide, re.MULTILINE)
        hexes = re.findall(r"#([A-Fa-f0-9]{6})", "\n".join(rows))
        self.assertEqual(len(hexes), 50)
        palette = (skill / "assets/inkerk-light.gpl").read_text().splitlines()
        self.assertEqual(palette[:3], ["GIMP Palette", "Name: inKerk Light", "Columns: 5"])
        self.assertEqual([list(map(int, row.split()[:3])) for row in palette[4:]],
                         [[int(color[i:i+2], 16) for i in (0, 2, 4)] for color in hexes])

    def test_private_corpus_location_is_not_packaged(self):
        ref = ROOT / "plugins/writing-techniques/skills/writing-techniques/references/corpus.md"
        self.assertNotIn("chatgpt.com/space/", ref.read_text())


if __name__ == "__main__":
    unittest.main()

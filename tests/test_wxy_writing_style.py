import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/wxy-writing-style"
SKILL = PLUGIN / "skills/wxy-writing-style"


class WritingStyleContract(unittest.TestCase):
    def test_standalone_catalog_registration(self):
        manifest = json.loads((PLUGIN / ".codex-plugin/plugin.json").read_text())
        catalog = json.loads((ROOT / ".agents/plugins/marketplace.json").read_text())
        entry, = [p for p in catalog["plugins"] if p["name"] == manifest["name"]]
        self.assertEqual(entry["source"]["path"], "./plugins/wxy-writing-style")
        self.assertEqual(manifest["skills"], "./skills/")
        self.assertTrue({"hooks", "mcpServers"}.isdisjoint(manifest))
        self.assertIn(f'版本：{manifest["version"]}', (SKILL / "SKILL.md").read_text())

    def test_modes_read_only_review_and_local_references(self):
        spec = (SKILL / "SKILL.md").read_text()
        self.assertIn("name: wxy-writing-style", spec)
        self.assertEqual(re.findall(r"^- \*\*\S+ / (draft|polish|review|adapt)\*\*", spec, re.M),
                         ["draft", "polish", "review", "adapt"])
        review = next(line for line in spec.splitlines() if "/ review**" in line)
        for fence in ("不写回", "不发布", "不输出整篇替稿"):
            self.assertIn(fence, review)
        for target in re.findall(r"\]\((references/[^)]*)\)", spec):
            self.assertTrue((SKILL / target).is_file(), target)

    def test_four_reading_entries_and_title_acceptance(self):
        spec = (SKILL / "SKILL.md").read_text().split("## 四个阅读入口单独设计和验收", 1)[1]
        for marker in (
            "标题单独拟、单独验", "把标题的承诺倒查到正文", "导读 / TL;DR",
            "主帖给一个能独立读懂的入口", "次日帖问一个不同的问题",
            "最后并排读", "不为短帖强造四个组件", "审稿模式仍然只提意见",
        ):
            self.assertIn(marker, spec)

    def test_narrative_and_staged_writing(self):
        spec = (SKILL / "SKILL.md").read_text()
        narrative = spec.split("## 有故事可讲的技术长帖与文章", 1)[1].split("## 四个", 1)[0]
        for marker in ("首句点题", "分别做了什么", "有出处", "第一次影响理解",
                       "当事人的归因", "先讲原本该怎么走", "后来怎样", "不套这个结构"):
            self.assertIn(marker, narrative)
        workflow = spec.split("## 一套写作顺序", 1)[1].split("## 共用写法", 1)[0]
        for marker in ("先用「写作技巧」", "再用「我的文风」成初稿", "润色同时用「我的文风」和「去 AI 味」",
                       "只审不改", "短帖是一件不复杂的事", "长帖介于短帖和文章之间"):
            self.assertIn(marker, workflow)
        self.assertIn("初稿后对照正文，再在润色时分别复核", spec)

    def test_genres_and_corpus_scope(self):
        genres = (SKILL / "references/genres.md").read_text()
        self.assertEqual(re.findall(r"^## (.+?)（", genres, re.M),
                         ["评论", "采访", "短点评", "新闻", "技术介绍", "个人回顾"])
        corpus = (SKILL / "references/corpus.md").read_text()
        for boundary in ("文章下方评论", "包括作者自己的", "受访者回答", "私人稿件", "不收录"):
            self.assertIn(boundary, corpus)


if __name__ == "__main__":
    unittest.main()

# Chrome 扩展商店搜索优化 · Chrome Web Store discovery

在本仓库市场已更新后运行：

    codex plugin add chrome-store-seo@wxy-codex-plugins

新任务可以直接说“准备这个 Chrome 扩展的送审材料”。也可显式调用 $chrome-store-seo。支持隐式匹配，非强制拦截。仅检查并提供建议，不操作商店。

[流程与来源](skills/chrome-store-seo/SKILL.md) · Python 3 离线检查，输入解包后的可信扩展目录：

    python3 skills/chrome-store-seo/scripts/check_listing.py path/to/dist

Checks package fields only. Strict JSON. Missing translations are flagged, not silently replaced. Review dashboard descriptions and assets separately.

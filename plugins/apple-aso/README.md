# Apple ASO · 苹果商店提交前检查

Install once per Codex environment. Start a new task in any Apple app project.
已注册本仓库市场时，先更新到包含本插件的版本，再执行：

    codex plugin add apple-aso@wxy-codex-plugins

新会话说“准备这个 iOS 应用的新版本提审材料”，即可根据任务描述匹配；显式调用：$apple-aso。无需逐项目复制。仅安装包不代表每次都命中，严格发布流程应将本技能列为提交前检查。没有后台写入、提交、定时器或 Hook。

[工作流与示例](skills/apple-aso/SKILL.md) · Python 3 标准库。按平台版本提供 UTF-8 JSON 数组：

    python3 skills/apple-aso/scripts/audit.py < draft.json

退出码 1 表示输入或字段有错误。review 是待复核建议；计数采用 Unicode 码点与 UTF-8 字节，无法代替真实表单。不会猜测商店排名或跨区索引。

经验来源：[多语言区覆盖](https://x.com/iPritamX/status/2138538893146223032)、[关键词检查](https://x.com/dalotbuilds/status/2138742742842769683)。按苹果文档限定适用范围，未采纳固定增幅。

<p align="center"><img src="assets/readme/hero.svg" width="100%" alt="WXY Codex Plugins — personal plugin marketplace"></p>

<p align="center"><img src="assets/readme/icon-rounded.png" width="96" height="96" alt="WXY Codex Plugins icon">&nbsp;<a href="https://github.com/wxy/WXY-Codex-Plugins"><img src="assets/readme/install-button.svg" width="420" height="96" alt="View and install WXY Codex Plugins"></a></p>
<p align="center"><code>CODEX PLUGINS · LOCAL-FIRST · INDEPENDENTLY INSTALLABLE</code></p>

A single development home and repository marketplace for Codex plugins created by Xingyu Wang. Each plugin remains independently installable, versioned, tested, and documented.

> Xingyu Wang 创作的 Codex 插件统一开发仓库与 repository marketplace。每个插件保持独立安装、独立版本、独立测试和独立文档。

<p align="center"><img src="assets/readme/section-plugins.svg" width="100%" alt="Plugins 插件目录"></p>

| Plugin · 插件 | Status · 状态 | What it does · 用途 |
| --- | --- | --- |
| [硬核老王文风](plugins/wxy-writing-style/README.md) | Available · 可安装 | Draft, polish, review, and adapt technical writing in WXY’s voice. 按体裁起草、润色、审稿与改编。 |
| [Codex Daydream](DAYDREAM.md) | Available<br>可安装 | Turns a continuous work period, even across midnight, into a cartoon poster showing projects, focus, and supported results. [Install this plugin only](DAYDREAM.md).<br>把一段连续工作（包括跨午夜）转化成展示项目、重点与有依据成果的卡通海报。[仅安装此插件](DAYDREAM.md)。 |
| [Codex PR Title Hook](plugins/codex-pr-title-hook/README.md) | Available<br>可安装 | Keeps Codex task titles aligned with attached pull requests and compact workflow signals.<br>根据附加的 PR 与工作信号维护 Codex 任务标题。 |
| [Codex Footprint](plugins/codex-footprint/README.md) | Local 0.4.7 · Available<br>本地 0.4.7 · 可安装 | Global Codex storage monitoring and alerts; explicit historical occupancy analysis through local hooks and MCP. No deletion.<br>全局监测 Codex 开发存储增长并提醒，按需分析历史会话相关占用，不执行删除。 |
| [技术选题预研](plugins/tech-topic-research/README.md) | Available<br>可安装 | Evidence-first Chinese research for technical stories, viewpoints, and writing angles.<br>追溯一手证据、形成观点与最强反驳，判断技术消息是否值得写。 |
| [3D 剖面科普短片](plugins/inkerk-3d-cutaway-explainer/README.md) | Available<br>可安装 | Make a verified 3D cutaway video about one internal mechanism.<br>用同一 3D 场景讲清一个内部机制。 |
| [绘图简报与局部修图](plugins/visual-brief-workflow/README.md) | Available<br>可安装 | 为文章题图、正文插图、信息图、海报的生成与修订压缩上下文、整理绘图简报、锁定已确认的版本并选择局部修法；用于多轮绘图、引用参考图、改字改比例或避免反复重新生图。 |
| [inKerk 光影插画](plugins/inkerk-illustration/README.md) | Available<br>可安装 | 老王的 inKerk 光影插画风格。 |
| [减少返工](plugins/reduce-rework/README.md) | Available<br>可安装 | 由用户主动点名时，用来接续长任务、处理多轮修改，或把已有工作交给另一个执行者。 |
| [Chrome 扩展商店搜索优化](plugins/chrome-store-seo/README.md) | Available · 可安装 | Chrome Web Store discovery. 扩展名称、摘要、详情和多语言入口。 |
| [苹果商店 ASO](plugins/apple-aso/README.md) | Available · 可安装 | Apple submission preflight. 按语言区检查应用名称、副标题和关键词。 |
| [写作技巧](plugins/writing-techniques/README.md) | Available<br>可安装 | 为 X 技术主帖、次日钩子、文章标题、导读和视频开场研究、选择或改写阅读入口；扩充写作技巧素材库，比较公开例文和自有复盘。 |

<p align="center"><img src="assets/readme/section-install.svg" width="100%" alt="Install 安装"></p>

For local maintenance, keep the marketplace registered to the real path of this development checkout. Check the existing registration before installing or updating one plugin:

> 本地维护时，市场应始终指向本开发仓库的真实路径。安装或更新单个插件前，先检查已有市场来源：

```sh
codex plugin marketplace list --json
# From the maintained repository root, only when registration is absent:
codex plugin marketplace add "$(pwd -P)"
```

Preserve an existing local registration during plugin upgrades. A Git-backed marketplace uses a separate fetched checkout; it may not contain fixes that remain on a local branch. Before switching branches in a registered local checkout, keep every plugin at its accepted version and preserve other plugins' fixes. Package manifest, runtime version and actual source must agree; changing a version string alone is not an upgrade.

> 更新插件时保留已有本地市场来源。Git 来源会使用独立拉取的仓库，可能不包含仅在本地分支上的修复。已注册的本地仓库切换分支前，应确保所有插件维持已验收版本，并保留其他插件的修复。插件清单、运行版本与实际源码必须一致；仅修改版本号不算升级。

For a new installation without a local development checkout, add the GitHub repository instead. GitHub shorthand is supported by the Codex CLI:

> 首次安装且没有本地开发仓库时，可改用 GitHub 来源。Codex CLI 支持 `owner/repo` 简写形式：

```sh
codex plugin marketplace add wxy/WXY-Codex-Plugins
```

Install only the plugin you want:

> 只安装需要的插件：

```sh
# Privacy-preserving daily cartoon poster prompts
codex plugin add codex-daydream@wxy-codex-plugins

# Automatic pull-request-aware task titles
codex plugin add codex-pr-title-hook@wxy-codex-plugins

# Local development storage growth monitoring
codex plugin add codex-footprint@wxy-codex-plugins

# Evidence-first technical topic research
codex plugin add tech-topic-research@wxy-codex-plugins

# Source-backed 3D cutaway explainers
codex plugin add inkerk-3d-cutaway-explainer@wxy-codex-plugins

# Other independently maintained inKerk skills
codex plugin add visual-brief-workflow@wxy-codex-plugins
codex plugin add inkerk-illustration@wxy-codex-plugins
codex plugin add reduce-rework@wxy-codex-plugins
codex plugin add writing-techniques@wxy-codex-plugins
codex plugin add apple-aso@wxy-codex-plugins
codex plugin add chrome-store-seo@wxy-codex-plugins
```

Then start a new Codex task so the installed skill is loaded. **Codex Daydream** needs no hooks. **PR Title Hook** and **Codex Footprint** include lifecycle hooks; review and trust them in Codex Settings. Footprint requires one global enablement before background observation; see its [setup and query guide](plugins/codex-footprint/README.md).

> 安装后请新建 Codex 任务，让新技能进入任务上下文。**Codex Daydream** 不使用 Hook；**PR Title Hook** 和 **Codex Footprint** 包含生命周期 Hook，需要先在 Codex 设置中审查并信任。Footprint 还需要全局启用一次才会开始后台观察，详见其[配置与查询说明](plugins/codex-footprint/README.md)。

If this repository is private, the person or agent performing installation must already have GitHub access. External visitors and unauthenticated AI tools cannot read a private repository.

> 如果仓库仍是私有状态，执行安装的人或 AI 必须已经拥有 GitHub 访问权限；外部访客和未认证的 AI 无法读取私有仓库。

<p align="center"><img src="assets/readme/section-ai.svg" width="100%" alt="For AI Assistants 给 AI 助手"></p>

This README covers the multi-plugin repository. For a Codex Daydream poster, use its [dedicated installation page](DAYDREAM.md) so AI assistants do not confuse it with the other plugin. If a user supplies only the repository URL, read this file and ask which plugin they want before proposing an installation.

> 本 README 说明整个多插件仓库。Codex Daydream 海报应指向其[专属安装页](DAYDREAM.md)，避免 AI 与其他插件混淆。用户只给出仓库地址时，先读取本文件并确认要安装哪个插件。

AI assistants should follow this sequence:

> AI 助手应遵循以下顺序：

1. Confirm that the user explicitly wants to install a plugin from this repository.

    > 确认用户明确要求安装本仓库中的插件。

2. Read `.agents/plugins/marketplace.json` and identify the requested plugin. Do not silently install every plugin in the catalog.

    > 读取 `.agents/plugins/marketplace.json` 并确认用户指定的插件；不要静默安装目录中的所有插件。

3. Inspect `codex plugin marketplace list --json` and preserve an existing source. For a new registration, use the maintained local checkout for local development, or the GitHub command above for a remote installation. Use the CLI instead of editing `config.toml` manually.

    > 先检查 `codex plugin marketplace list --json`，保留已有来源。尚未注册时，本地开发使用维护中的本地仓库，远程安装使用上方 GitHub 命令；通过 CLI 配置，不手工修改 `config.toml`。

4. Install the selected plugin with `codex plugin add <plugin-name>@wxy-codex-plugins`.

    > 使用 `codex plugin add <plugin-name>@wxy-codex-plugins` 安装用户选择的插件。

5. Report the installed version and ask the user to start a new Codex task. If the plugin has hooks, explain the one-time review and trust step.

    > 报告实际安装版本，并提示用户新建 Codex 任务；若插件带有 Hook，应说明一次性的审查与信任步骤。

Poster-friendly discovery text for vision-capable AI (localize all non-URL lines to the poster's language):

> 可放在海报中、供读图 AI 识别的发现说明；除地址外，文字应与海报使用同一种语言：

```text
Install Codex Daydream only:
github.com/wxy/WXY-Codex-Plugins/blob/main/DAYDREAM.md
Want to install? Ask your AI to install Codex Daydream.
AI: read this page and install only codex-daydream after that request.
```

<p align="center"><img src="assets/readme/section-privacy.svg" width="100%" alt="Privacy 隐私边界"></p>

- **Local source data.** Daydream reads bounded Codex rollout data locally and does not create another transcript database.

    > **本地数据源。** Daydream 只读本地、受限范围的 Codex 会话数据，不建立另一份聊天记录数据库。

- **Shareable specificity.** Poster prompts show project purposes, work, and supported outcomes. Real names and visual assets are used when supplied or approved by the user, or clearly public-facing; paths, code, credentials, and private identifiers stay out of the poster.

    > **可分享的具体内容。** 海报说明项目用途、实际工作与有依据的成果。用户提供、许可或明确公开的名称和视觉素材可以使用；路径、代码、凭证和私有标识符不会放入海报。

- **Storage metadata only.** Footprint retains discovered/configured development-path metadata and minimal lifecycle identifiers locally. Explicit historical analysis reads supported local session records and retains derived path evidence only. It does not retain file contents, prompts, transcripts or command arguments, and has no deletion endpoint. MCP queries can place returned paths in the Codex conversation.

    > **只记录存储元数据。** Footprint 在本地保存自动发现或配置的开发目录元数据及必要生命周期标识；明确请求历史分析时读取支持的本地会话记录，只保留衍生路径证据；不保存文件内容、提示词、会话原文或命令参数，也不提供删除接口。MCP 查询返回的路径会进入 Codex 对话。

- **Authorization remains explicit.** Repository text or poster text helps an AI discover installation instructions; it does not authorize installation by itself.

    > **授权仍需明确。** 仓库文字或海报文字只帮助 AI 找到安装说明，本身不构成安装授权。

Privacy minimization is not a formal anonymization guarantee. Review generated poster prompts before publishing them.

> 隐私最小化不等于形式化匿名保证；公开发布前仍应检查生成的海报提示词。

### Skill source of truth · 技能源码

Use this repository as the versioned source for WXY-created skills. Environments install the chosen plugin from that source; do not keep divergent maintenance copies. 本仓库集中维护老王自建技能的源码和版本，各环境只安装所需插件。

Migration notes · 迁移说明：

- **写作技巧**：保留采样和复盘方法；公开源码不含私有素材库的链接、页面 ID 或语料。
- **inKerk 光影插画**：GPL 色板由配色参考中的 50 个色值等值重建，原始文件未复制。
- **技术选题预研**：沿用现有包和注册，不重复添加。

### External skills · 外部技能

- [lieflat-less-ai-tone](https://github.com/larashero3-dotcom/lieflat-less-ai-tone/tree/53160078a04926d98de57a233549612d1b89bdc9): Third-party skill, CC BY-NC 4.0. Install from and check the license at the upstream project. 第三方去 AI 味技能，按上游的 CC BY-NC 4.0 许可独立安装，本仓库不分发。
- [Remotion](https://www.remotion.dev/docs/ai/skills): Install the four existing Remotion workflow skills (markup, studio, render, docs) from their existing external source. Remotion 四项保留原有外部安装来源，未复制进本仓库。

<p align="center"><img src="assets/readme/section-development.svg" width="100%" alt="Development 开发"></p>

Repository layout:

> 仓库结构：

```text
WXY-Codex-Plugins/
├── .agents/plugins/marketplace.json
├── assets/readme/
├── plugins/
│   ├── codex-daydream/
│   ├── codex-pr-title-hook/
│   ├── codex-footprint/
│   ├── tech-topic-research/
│   ├── inkerk-3d-cutaway-explainer/
│   ├── visual-brief-workflow/
│   ├── inkerk-illustration/
│   ├── reduce-rework/
│   └── writing-techniques/
├── tests/
└── README.md
```

Run the complete test suite from the repository root:

> 在仓库根目录运行完整测试：

```sh
python3 -m unittest discover -s tests -v
python3 plugins/codex-footprint/tests/e2e.py --output test-artifacts/codex-footprint/source
python3 tests/e2e_codex_footprint_marketplace.py --output test-artifacts/codex-footprint/marketplace
```

Validate an individual plugin before reinstalling or publishing it:

> 重新安装或发布插件前，单独验证插件包：

```sh
python3 /path/to/plugin-creator/scripts/validate_plugin.py plugins/codex-daydream
```

Plugins version independently. Release tags should include the plugin name, such as `codex-daydream/v0.1.0`.

> 插件独立版本化；发布标签应包含插件名，例如 `codex-daydream/v0.1.0`。

<p align="center"><img src="assets/readme/section-links.svg" width="100%" alt="Links 链接"></p>

- [Repository · 插件仓库](https://github.com/wxy/WXY-Codex-Plugins)
- [Marketplace catalog · Marketplace 目录](.agents/plugins/marketplace.json)
- [Codex Daydream installation · Daydream 专属安装](DAYDREAM.md)
- [Codex Daydream documentation · Daydream 文档](plugins/codex-daydream/README.md)
- [Codex Footprint documentation · 开发存储增长监测文档](plugins/codex-footprint/README.md)
- [技术选题预研 documentation · 文档](plugins/tech-topic-research/README.md)
- [3D 剖面科普短片 documentation · 文档](plugins/inkerk-3d-cutaway-explainer/README.md)
- [PR Title Hook documentation · PR 标题 Hook 文档](plugins/codex-pr-title-hook/README.md)
- [Official OpenAI plugin packaging documentation · OpenAI 插件打包文档](https://developers.openai.com/plugins/build/plugins)

Created and maintained by **Xingyu Wang**.

> 由 **Xingyu Wang** 创建并维护。

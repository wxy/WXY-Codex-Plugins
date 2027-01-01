---
name: chrome-store-seo
description: 跨项目准备 Chrome 浏览器扩展上架、提交新版、Chrome 网上应用店多语言详情、扩展商店搜索与自然获客时主动采用。Use before Chrome Web Store (CWS) extension submissions, listing localization and discovery optimization. 不用于普通扩展开发调试、网页 SEO 或苹果商店提审。
---

# Chrome 扩展 · 搜索与安装前检查

在交付 Chrome 送审材料前运行，用户无需说 SEO。先识别平台；跨商店项目分开给稿。默认只读，提出改动，不改包、不提交、不变更可见性、权限或隐私声明。遇到用户要求原样发版时仅提示风险。

## 先分清搜索入口

- 商店内自然搜索：确认项目是目标版本、目标地区、公开可发现；核对真实类别、语言和上架状态。新发布后索引可能有延时。若是非公开分发，解释为什么搜不到，不擅自转公开。
- 首页、分类和推荐：用真实类别、易辨认图标、可读摘要和能展示结果的截图争取点击；它们不是可购买的排名承诺。不要把徽章或图片文字当作确定的索引字段。
- 外部自然搜索与直接访问：若项目已有官网、使用文档或公开仓库，建议用一个真实问题做页面标题，首段说明解决办法，用完整产品名链接到核实过扩展 ID 的商店页。避免复制大量近似落地页。链接、官网和商店展示的功能与隐私说法必须一致。只建议，不自动发帖、改站或制造评价。

## 从用户问题写到字段

1. 查项目、构建后的 manifest.json、商店当前文案、支持反馈和可用数据。提炼“用在什么地方、要完成什么动作、最后看到什么”。区分品牌搜索、任务搜索、同义叫法与具体场景。按实现证据和相关性选主意图，其余用场景说明。没有数据就标候选，不编搜索量、排名和增长百分比。
2. 包内 name（最多 75 字符）：保留品牌，用简短、可读的用途短语消歧；会出现在安装提示和扩展管理页。description 是搜索结果摘要（纯文本最多 132 字符），第一句说明动作与结果，能独立阅读。没有苹果式关键词栏，不交付逗号词串，不堆品牌或竞品，不暗示官方关系。
3. 后台详细描述单独写。首段给出一个具体使用结果，接着写最短操作路径、2–3 个确实支持的情景、必要权限用途、数据去向与限制。正文自然覆盖相关用词，删重复、无关词、伪评价与未证实的隐私承诺。对比：不要写 “Chart, Graph, Stats, Data, Analytics”；宜写 “Select a table on a web page to see which month had the most sales.” 仅在确有此功能时采用。
4. 检查 default_locale、_locales/<代码>/messages.json 与 __MSG_…__；逐项展开真实字段，不以占位符长度代替最终长度。按目标语言重新找用户叫法，不逐字翻译。核对后台每个语言的详细描述、截图及视频；不能把缺译回退当作已翻译。首张图用真实界面表现一次输入和结果，避免真实用户隐私。不得把开发中未发布的功能写入现版。
5. 运行 python3 scripts/check_listing.py 扩展解包根目录。仅限可信本地构建目录，脚本只读清单和消息文件，不运行扩展。缺译是复核提示；人工检查实际回退、单一用途、数据披露与权限一致性，无法取得构建包就标未验。按最新官方文档和后台字段复核。

## 官网检查：从网页到安装或使用（每次提审都列出）

- 逐语言核对产品页和演示页。将按钮目标与已核实的正式扩展 ID 对照，确认直达正确的 Chrome Web Store 详情页，检查可见性和地区限制。入口靠近功能演示，清楚说明将前往商店。禁止暗示网页可静默或内联安装，不链接来历不明的安装包。
- 在桌面 Chrome 区分未安装、已安装、禁用或无法确认。未安装或未知时保留商店入口；已安装可展示真实的使用指引（如工具栏入口）。只有项目确有此能力时才建议直接打开功能；若使用 externally_connectable，仅允许必要的可信站点，验证来源和消息，只接受明确动作。无回应不能断定未安装，不为检测而扩大权限。
- 输出页面、实际落点、ID 一致性、安装后入口及待测项。无官网标不适用，未实测标待核。与离线清单检查分列；不自动改站、安装、发消息或变更权限。Android 原生应用和 PWA 安装提示不适用于桌面扩展。

## 输出给项目

交付一份按语言划分的清单：目标用户的查询 → 由哪个字段或页面回答；每个 locale 的可复制名称、摘要及字符数、独立详细描述和首图建议；分别标注需重新打包的字段、后台可编辑项和可选站外入口。已有表现好的字段说明保留理由。列出阻塞、未知与可选改进。记录版本、地区和基线，发版后同口径比较曝光、商店访问与安装，能区分来源时单列，不把推广流量算成搜索提升。

## 官方依据
- https://developer.chrome.com/docs/webstore/discovery
- https://developer.chrome.com/docs/webstore/best-listing
- https://developer.chrome.com/docs/webstore/cws-dashboard-listing
- https://developer.chrome.com/docs/extensions/reference/manifest
- https://developer.chrome.com/docs/extensions/reference/api/i18n
- https://developer.chrome.com/docs/webstore/troubleshooting
- https://developer.chrome.com/docs/extensions/mv2/inline-faq
- https://developer.chrome.com/docs/extensions/develop/concepts/messaging#external-webpage

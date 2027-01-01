---
name: apple-aso
description: 在任何 iOS、iPadOS、macOS 项目准备苹果商店上架、提审、版本更新提交、App Store Connect 元数据或多语言商店文案时自动执行，包括“准备送审”“帮我提交新版”“优化标题/副标题/关键词”。Use for App Store submissions, Mac App Store releases, ASO and localized listings. 只做发布前检查和建议，不代为提交。不用于纯构建、TestFlight 内测、审核状态查询或非苹果商店。
---

# Apple ASO · 上架前检查

在交付提交材料或执行已另行授权的提交动作**之前**主动检查，无需用户说 ASO。项目有自己的流程时把结果并入其发布清单。用户限定不改文案时只读核查，既有审核中的版本不动。技能本身不授权改后台、改品牌、开新版本或发布。

## 1. 先认准版本与市场

- 从项目发布说明、当前功能、现有商店文案和获准读取的 Connect 记录核实 App、平台、版本、可编辑状态、主语言、已选销售地区和已有本地化。区分已上线、待审和本地草稿。没有后台资料就交付标注假设的候选稿，不虚构现状。
- 查下方苹果实时地区表，输出“目标商店 → 支持的语言区 → 已有 / 建议补充”。销售范围决定哪里上架；关键词按平台版本和精确 locale 维护，不按国家重复上传。一个 locale 影响多个商店，只交一行。同一 App 的名称和副标题属于共享信息，变动先查其他平台。
- 例：美国可用 en-US、es-MX 等；澳大利亚可用 en-AU 和 en-GB；加拿大可用 en-CA 和 fr-CA；中国大陆可用 zh-Hans 和 en-GB。en-GB 不是美国额外的英文栏。已有语言列表不等于可添加列表。按完整语言区匹配，禁止按 en 前缀取第一行；遇到模糊映射保留原稿并提示核实。
- 新增语言需完整检查名称、副标题、描述、截图、预览和本地化承接能力。新语言可能继承主语言截图，描述和关键词另填。不要为扩词制造用户看不懂的页面或暗示应用内支持未实现的语言。

## 2. 每种语言先构造搜索意图，再分配字段

1. 列出用户要做的事、场景、功能、同义词和本地叫法。优先用真实用户用语、获准使用的搜索数据和反馈；没有量级数据就标“待测”，不给虚构排名。先删不相关词，再按使用意图、产品匹配与差异排序。保留有效旧词，说明换掉的理由。
2. 名称 2–30 字符：品牌完整，读者能辨认用途，必要时加一个核心搜索词。不截断单词，不硬凑满。副标题最多 30 字符：补充一个具体用途、对象或差异，避免复读和空泛评价。读一遍两行连在一起是否自然；先确定这两行再写隐藏词。
3. 关键词：用半角逗号分隔，逗号两边不加空格；必要的短语内部可保留空格。去除本栏重复、名称、副标题、开发者名和类别已覆盖的词。省去 app、价格词、无意义修饰、已写单数的普通复数；勿机械拆中文、删有意义的词形或假设所有语言自动变形。避开其他产品名、未授权商标、无关热词、误导功能。不要把推广文本当关键词栏。
4. 跨语言区：同一市场覆盖的多个版本优先互补，但各自要自然、服务本地用户。比较 flashlight / torch 等实际叫法。重叠词列理由，不强制跨语言去重，不承诺拼接、排名或流量倍增。每个地区版本也可能是另一市场的主要页面。
5. 有明显不同的搜索意图与对应截图时才建议自定产品页面 (CPP)。按平台核实可用性，从最近已获批版本中选择已有关键词，给不同页面分配独特组合；获批且可见才可能出现在自然搜索中。它分流既有词，不扩充关键词额度，也不要求买广告。

## 官网检查：从网页到安装或打开（每次提审都列出）

- 用正式数字 App ID 和已确认的商店链接，逐语言核对 iOS/iPadOS 产品详情页及对应的在线体验页。检查实际返回的 HTML head 中是否只有一条匹配的 `<meta name="apple-itunes-app" content="app-id=YOUR_NUMERIC_ID">`，并保留可访问的普通商店链接。多产品首页不默认绑定某个应用。仅 Mac 产品不套用 iOS 横幅。
- Safari Smart App Banner：未安装时引导查看商店，已安装时打开应用。区分源码存在、线上标签匹配和真机已验证。设备不兼容、地区未上架或用户已关闭等情况会影响展示。不要把横幅当作上架或直接安装的保证。
- 只有已实现并验证深链时再建议 app-argument。打开应用和恢复当前网页状态分开测试；绝不把草稿正文、凭证或个人信息拼入 URL。
- 输出页面、期望 ID、实际入口、未安装/已安装表现、待测与修复建议。无对应页面标不适用，未实测标待核。与离线字段检查分列，非审核硬门槛。只读，不部署、不代安装。

## 3. 校验并交付

对每个平台版本分别运行技能目录下的 python3 scripts/audit.py < draft.json。输入 UTF-8 JSON 数组，每个 locale 一行，例如：
[{"locale":"en-US","name":"Trail Notebook","subtitle":"Save hikes offline","keywords":"journal,route,mountain","category":"Travel","developer":"Example Studio"}]

脚本不联网。没有运行环境就逐项手查并指出未实测。苹果搜索指南写 100 字符，字段参考写 100 字节；同时计字符和 UTF-8 字节（含逗号）。优先交付两者都在 100 内的字符串；仅字节超出给保守备选，并在真实编辑框核验，不能断言必被拒。字段参考的单词长度提示也需在短中文词等场景核验。自动分词不可靠，人工复核词形、中文重叠、商标、类别与真实功能。

输出：① 版本与市场映射；② 每个精确 locale 单独列可复制的名称、副标题、关键词，计数放在值外；③ 与旧稿相比新增/删去的意图、保留的重叠和待核项；④ 提交前需解决的问题，若无改动价值明确建议保留。已上线更新保留原值和日期，按地区比较相近周期的 App Store 搜索来源曝光、下载与转化，注明推广等干扰，不归因到未经测量的单词。

## 官方核对入口
- https://developer.apple.com/app-store/product-page/
- https://developer.apple.com/app-store/search/
- https://developer.apple.com/app-store/review/guidelines/#accurate-metadata
- https://developer.apple.com/help/app-store-connect/reference/app-information/platform-version-information/
- https://developer.apple.com/help/app-store-connect/reference/app-information/app-store-localizations/
- https://developer.apple.com/help/app-store-connect/manage-app-information/localize-app-information/
- https://developer.apple.com/help/app-store-connect/create-custom-product-pages/configure-multiple-product-page-versions/
- https://developer.apple.com/documentation/webkit/promoting-apps-with-smart-app-banners

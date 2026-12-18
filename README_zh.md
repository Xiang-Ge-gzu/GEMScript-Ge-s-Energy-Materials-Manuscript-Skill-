# GEMScript · Ge’s Energy & Materials Manuscript Skill

[English](README.md) · [简体中文](README_zh.md)

**从实验图表到英文稿件。** GEMScript 面向储能和材料研究。已有中文笔记时，用 ge-lab-writing 生成三版对照。手里只有原始数据和主图时，可以先绘图、规划论证，再逐段写作并核查图文。

[开始写作](ge-lab-writing/SKILL.md) · [查看训练资料](training/) · [单文件指南](跨平台写作指南.md) · [v1.1.2 下载](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/tag/v1.1.2)

[快速开始](#start) · [项目框架](#architecture) · [技能索引](#skills) · [校准与复核](#training) · [贡献](#credits) · [参考文献](#papers)

## v1.1.2 · 按需加载与科学翻译

[新版安装包](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.2/GEMScript-Skill-v1.1.2.zip) · [跨平台写作指南](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.2/GEMScript-Guide-v1.1.2.md) · [更新与回归报告](GEMScript-Report-v1.1.2.md) · [校验值](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.2/SHA256SUMS.txt)

当前源码使用 [统一初版流程](ge-lab-writing/references/workflow.md)。按任务读取章节，仅在有依据时进行[学术增强](ge-lab-writing/references/enhancement.md)。初版确定后，[课题组润色](ge-lab-writing/references/style.md)只调整表达。只校对语法时直接修正，不扩写。安装当前版本请复制本仓库的完整 ge-lab-writing 文件夹。整份单文件指南仍占全部输入长度。

## 按手头的材料选择入口

**[项目导航](项目导航.md)** · [正文与 SI](training/data/) · [改稿样本](training/data/revisions.md) · [训练流程指引](训练流程指引.md) · [跨平台写作指南](跨平台写作指南.md)

| 已有材料 | 先用哪个技能 | 拿到什么 |
|---|---|---|
| 中文口述、英文草稿、SI 或投稿信 | [ge-lab-writing](#lab-writing) | 中文、初版英文和课题组风格终稿 |
| 几张主图和一个研究问题 | [energy-materials-paper-writing](#paper-writing) | 逐图论点、缺失证据与章节提纲 |
| 论文初稿、图表和补充材料 | [逻辑自查](#logic-review) | 分级问题、双语修订和作者待核项 |
| 拉曼或 LSV 数据、Origin 工程 | [origin-scientific-plotting](#origin-plotting) | 可编辑的图和拟合或阈值核查结果 |

只需其中一个技能时可直接使用。下图以同一篇论文为例，箭头表示作者审核后传给下一步的材料。

```mermaid
flowchart LR
 A["原始数据"] --> B["OriginPro 绘图"]
 B -->|主图与 SI| C["论文结构规划"]
 C -->|提纲与证据| D["ge-lab-writing · 按章节起草"]
 E["实验笔记"] --> D
 D -->|核验并冻结主张| G["Ge 风格润色"]
 G -->|三版对照| F["逻辑自查"]
 B -->|原图与数据| F
 F -->|作者核实后修订| D
```

<a id="start"></a>

## 快速开始

**第一次使用**　上传[跨平台写作指南](跨平台写作指南.md)后，可把下方指令保存到项目中。只看某项规则时可直接跳到[三版对照](跨平台写作指南.md#冻结与交付)、[投稿信](跨平台写作指南.md#英文投稿信与返修信)、[改稿规则](跨平台写作指南.md#ge老师改稿指南)或[期刊适配](跨平台写作指南.md#期刊适配)。

> 请按 GEMScript 整理我接下来提供的材料。先核对样品、测试条件、数据与不确定性，再输出中文、初版英文和最终英文稿。缺失信息单列待核。

**对话平台**　下载 [Markdown 指南](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.2/GEMScript-Guide-v1.1.2.md)，上传到 ChatGPT 项目、Claude 项目或 Gemini Gem 的知识库。在 DeepSeek、Kimi 等支持附件的对话里也可直接上传。若平台不支持 Markdown，粘贴指南正文。新会话没有共享知识库时需重新提供。

**本地助手**　下载 [写作技能包](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.2/GEMScript-Skill-v1.1.2.zip)，解压后复制整个 ge-lab-writing 文件夹，保留 references。下列路径相对于论文项目根目录。其他三个技能从本仓库对应目录单独获取。

| 工具 | 文件入口 | 调用 |
|---|---|---|
| Codex | `.agents/skills/ge-lab-writing/SKILL.md` | `$ge-lab-writing` |
| Claude Code | `.claude/skills/ge-lab-writing/SKILL.md` | `/ge-lab-writing` |

**试写一段**（模拟数据）

> 按 GEMScript 写结果段，给出三版对照。同一条件下，对照组容量保持率为 82%，改性组为 91%。原因还没有验证。

| 中文整理稿 | 初版英文 | 最终英文稿 |
|---|---|---|
| 相同条件下，对照组和改性组的容量保持率分别为 82% 和 91%。机理尚未验证。 | Under identical conditions, capacity retention was 82% for the control and 91% for the modified sample, a difference of 9 percentage points. The mechanism remains unverified. | Under identical conditions, the modified sample retained 91% of its capacity, 9 percentage points more than the control (82%). The mechanism remains unverified. |

差值为 9 个百分点。两版英文都应保留机理的不确定性。长文按三个完整区块交付。投稿前提供目标期刊、稿型和投稿阶段，并核对最新作者指南。

<a id="architecture"></a>

## 项目框架与初稿来源

**ge-lab-writing v1.1.2 把科学写作和个人风格润色分成两个阶段。** 初版确定“要表达哪些科学主张”，终稿处理“怎样把这些主张写得更清楚”。如果只要求校对语法，直接改原句即可。

### 初版如何形成

[统一初版流程](ge-lab-writing/references/workflow.md) 借鉴了 [nature-skills 的 nature-writing](https://github.com/Yuan1z0825/nature-skills/tree/main/skills/nature-writing) 的章节组织方法，以及 [Scientific Agent Skills 的 scientific-writing](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/scientific-writing) 的证据审查方法。两者已整合为一套本地规则，不需要安装或依次运行两个外部技能。

```mermaid
flowchart TD
 A["口述、笔记或英文稿"] --> B{"识别任务"}
 B -->|仅校对| C["只修正指定问题"]
 B -->|信件或格式| D["读取对应专用指南"]
 B -->|论文写作| E["第一阶段 · 核对原意与实验条件"]
 E --> F["只读当前章节规则"]
 F -->|有依据且允许| G["补充意义、解释机理或突出创新"]
 F -->|无需增强| H["核验并保存初版英文"]
 G --> H
 H -->|只要初版| I["交付初版"]
 H -->|需要终稿| J["冻结主张、条件和证据强度"]
 J --> K["第二阶段 · Ge 风格润色"]
 L["按需查阅句型或加权偏好"] -.-> K
 K --> M{"回对原稿和初版"}
 M -->|措辞偏移| K
 M -->|科学错误| E
 M -->|一致| N["默认交付中文、初版英文和终稿"]
```

### 两个阶段分别能改什么

| 阶段 | 可以做什么 | 需要守住的边界 |
|---|---|---|
| [初版英文](ge-lab-writing/references/enhancement.md) | 结合对照、表征和已知研究背景，按需提炼研究意义、提出机理解释、突出相对已有方案的改进。 | 只有现象时，把待验证的解释放在正文外。方法和图注不添加上述内容。实际补充了推论时，在稿外注明依据。 |
| [Ge 风格终稿](ge-lab-writing/references/style.md) | 参考 ge老师的改稿习惯调整主语、语序、搭配和衔接。 | 不增删独立科学信息，不强化结论。发现初版科学错误时先修正初版，再同步终稿。 |

例如，材料只说明“提高电解液浓度后，自放电减慢”，两版都不能断言离子迁移受限。若另有匹配条件的扩散测量支持，初版可以提出可能解释，终稿仍须保留不确定性。

<a id="skills"></a>

## 技能索引与使用指南

从仓库复制对应文件夹到项目的技能目录。下面的请求可以直接粘贴，替换图号和实验条件即可。

<a id="lab-writing"></a>

### 01 · ge-lab-writing | 课题组写作与润色

[技能入口](ge-lab-writing/SKILL.md) · [校准依据](#training) · [v1.1.2 更新与回归报告](GEMScript-Report-v1.1.2.md)

**按任务和章节加载。** 提供原稿、目标章节、实验条件、对照和未确认的信息。目录版只读取当前步骤需要的文件，默认不读取训练库。单文件指南可以按章节执行，但整份上传仍会占用全文长度。

| 你的任务 | 使用的规则 | 可以直接这样问 |
|---|---|---|
| 写摘要或引言 | [题名与摘要](ge-lab-writing/references/abstract.md) 或 [引言](ge-lab-writing/references/introduction.md) | 根据这组对照突出设计差异，不声称首次报道。 |
| 整理实验方法 | [实验](ge-lab-writing/references/methods.md) | 保留每份称量、加入顺序和引文，不补写机理。 |
| 写结果、讨论或结论 | [结果与讨论](ge-lab-writing/references/results.md) 或 [结论](ge-lab-writing/references/conclusion.md) | 区分实测结果和可能解释，列出新增解释的依据。 |
| 写图注或 SI | [图注与 SI](ge-lab-writing/references/caption.md) | 按图 4a–d 顺序描述各面板，不推断未测性能。 |
| 写信或核对格式 | [投稿与返修信](ge-lab-writing/references/cover-letter.md) 或 [期刊适配](ge-lab-writing/references/journal.md) | 只检查目标期刊的格式，不改正文。 |

**控制输出范围。** 说“只给初版英文”即可跳过个性化润色。说“初版已定，只按 Ge 风格润色”可直接进入第二阶段。默认三版中，两版英文可以相同，均为 AI 草稿，不能计为老师亲改记录。

按需参考 [改稿案例](ge-lab-writing/references/ge-style.md) · [英文句型](ge-lab-writing/references/english-patterns.md) · [加权偏好](ge-lab-writing/references/weighted.md)

<a id="paper-writing"></a>

### 02 · energy-materials-paper-writing | 能源材料论文写作

[energy-materials-paper-writing/SKILL.md](energy-materials-paper-writing/SKILL.md)

**有了主图，如何把结果组织成一篇论文？** 这项技能适合规划全文、调整章节顺序和准备投稿。若只需将一段中文改成课题组风格的英文，可直接使用 [ge-lab-writing](ge-lab-writing/)。

1. **提供材料**　目标期刊与稿型、核心问题、主图及图注、实验条件、对照样品和主要数据。
2. **安排论证**　从引言中的研究缺口出发，为每组图明确要回答的问题、直接观察、可能解释和可支持的结论。方法部分单列复现实验所需的条件。
3. **交付与自检**　按需提供提纲、单节或英文全文，核对术语、时态、文献比较口径及结论边界。技能内的篇幅建议以目标期刊最新要求为准。

#### 如何组织五个章节

| 章节 | 写作起点 | 作者检查 |
|---|---|---|
| 摘要 | 六步组织背景、难题、策略、证据、结果与意义，建议 150–220 词 | 最重要的数字是否带有测试条件？ |
| 引言 | 用 3–4 段收窄到可检验的性能权衡 | 现有方案的局限能否引出本研究？ |
| 方法 | 按实验顺序列出材料、制备、测试和归一化基准 | 能否复现实验？ |
| 结果与讨论 | 模型 → 模拟 → 合成与对照 → 半电池诊断 → 器件验证 → 同口径对比 | 只采用已有证据支持的环节。 |
| 结论 | 用一段回扣问题、策略、定量结果和适用边界，建议 120–180 词 | 是否引入未经验证的新主张？ |

原技能另列 18 条写作规则和 8 项终检。写 *ACS Energy Letters* 快讯时聚焦最强证据，写 *Energy Storage Materials* 长文时展开关键对照和验证过程。

> 示例：计划投 Energy Storage Materials。请根据图 1–5 先列结果段提纲，每张图写出能支持的主张和仍缺的对照。确认后再写摘要。

<a id="logic-review"></a>

### 03 · 逻辑自查 | 科研论证与图文核对

[逻辑自查/SKILL.md](逻辑自查/SKILL.md)

**当正文说“证明了机制”时，图中究竟测到了什么？** 提交前可把结果段、图表、图注、对应方法和 SI 一起交给这项技能。缺失原图时，只能核查已提供的文字和数据。

审查覆盖物理化学合理性、段落推理、图文与跨章节一致性、审稿人可能的质疑、科研英语及交付格式。每次逐段审查按三部分返回。

- **问题清单**　按严重程度定位问题；无问题时标明通过。
- **双语修订**　每段修订英文后紧跟对应中文。
- **作者确认项**　列出需核实的数据、机制解释和应同步修改的图面标注。

**核查示例**　图例标为 μA，正文却写 mA，先回查仪器导出单位和换算过程。电极电位要注明参比电极，器件电压要明确两端测量条件。比较负结合能时同时检查数学大小和物理含义。

需要回写 Word 时先备份副本，校验 XML、图片哈希和引用关系，并在 Word 中复查版式。

> 示例：请核对图 3、表 S2 与第 2.3 节中的质量归一化基准。若电极质量和活性物质质量混用，请标出受影响的比较，不要自行换算缺失数据。

<a id="origin-plotting"></a>

### 04 · origin-scientific-plotting | OriginPro 科研绘图

[origin-scientific-plotting/SKILL.md](origin-scientific-plotting/SKILL.md)

**从原始数据生成可编辑图表。** 实际绘图需要可访问本地文件的 Windows 环境、OriginPro、Python 和 pywin32。技能通过 COM 和 LabTalk 操作 OriginPro。普通聊天窗口可用于规划图表或编写脚本。

| 场景 | 需要提供 | 输出与核验 |
|---|---|---|
| 拉曼光谱 | 波数、强度、基线区间及有依据的峰位约束 | 检查背景扣除与分峰依据，按需生成正文局部图、SI 宽区间验证图和拟合汇总表。 |
| LSV 稳定窗口 | 电位、电流、参比电极、单位及判定阈值 | 核对列映射与阈值交点，绘制主图和局部放大图。 |

默认交付可编辑的 `.opju` 项目。需要 PNG 或 TIF 时请指定格式、尺寸及分辨率。修改已有项目时先备份，复核数据列、坐标、单位、图例和文字重叠。

**两条绘图路径**

- 拉曼分峰：先核查宽区间基线和相邻峰背景，再按有依据的峰位约束拟合。正文展示目标区间，SI 展示完整区间与背景处理，便于复核峰面积。
- LSV：先核对扫描方向和电流单位，再按指定判据读取交点。插图应使用同一组数据，放大阈值附近区域。

自动化脚本应逐列写入并明确 X/Y 属性，在临时目录预览，保存后释放本次创建的 COM 实例。

> 示例：请用所附 LSV 数据绘制主图并放大阈值附近区域。沿用模板配色，保留原始工作表，另存为 LSV_review.opju，并导出 600 dpi TIF。

## v1.1.1 · 第一轮写作校准

[七组对照](training/calibration/round-01/强化训练语料.md) · [65 条修订分析](training/calibration/round-01/逐条分析.md) · [复写与证据](training/calibration/round-01/分析报告.md) · [回归检查](training/calibration/round-01/)

本轮从两段摘要和一段结论中提取 36 处插入和 29 处删除，按语义整理为 16 组。另四段实验文字作为对照。新版逐项检查试剂职责、条件归属和机制证据，默认保留独有数据。例如，若 70 °C 只对应浸出实验，就不能把它移到最佳回收效率前。

<a id="training"></a>

## 训练资料与复核

**[训练流程指引](训练流程指引.md)** 分为[公开版复核](训练流程指引.md#verify)与[本地增量训练](训练流程指引.md#update)。新增资料按 DOI、题名和哈希去重，正文与 SI 分开处理，核对人工修订后再调整规则。校验通过才归档并重新导出指南。

[training](training/) 是校准写作规则的数据与分析目录。规则更新不涉及模型权重训练。

```mermaid
flowchart LR
 A["39 篇论文"] --> B["228 个章节"] --> C["年份与 JIF 加权"]
 D["189 组修改分析"] --> E["核对改动意图"]
 C --> F["人工复核规则"]
 E --> F
 F --> G["ge-lab-writing"] --> H["跨平台指南"]
```

[分篇语料与 11 份 SI 节选](training/data/) · [修改对照](training/data/revisions.md) · [8 组投稿信节选](training/data/letters.md) · [论文权重](training/论文权重.csv) · [词组统计](training/加权词组.csv)

2018 年及以前的 11 篇仅作对照。27 篇研究论文和 1 篇综述分开统计。每个表达按篇计数，按三年半衰期和库内期刊排名加权。投稿信与改稿存在重合。用 Python 3.11+ 在仓库根目录核验 836 行统计。

```shell
python -X utf8 training/check_public.py
```

[清洗包](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.1/GEMScript-Training-v1.1.1.zip) 支持复算。原件作为独立附件存放在 [v1.1.0](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/tag/v1.1.0)，按[文件索引](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.0/GEMScript-Originals-Index.csv)定位，复用前核对授权。

<a id="credits"></a>

## 贡献与维护

- [BadGuy-hang](https://github.com/BadGuy-hang) · 课题组写作技能、训练语料、加权统计和复核工具。
- [xliu103](https://github.com/xliu103) · 能源材料论文写作、逻辑自查、Origin 绘图及[交接资料](energy-materials-paper-writing/xliu)。

反馈请提供脱敏输入、实际输出、期望改法及理由。AI 生成稿与作者亲改样本分开记录。修改主技能后运行 `python -X utf8 export_guide.py`，复查指南并按功能提交。参阅[维护说明](MAINTAINING.md)和[版本记录](CHANGELOG.md)。

<a id="papers"></a>

## 核心学习与提炼文献源（葛翔教授课题组代表作）

**GEMScript** 的论文框架、证据链组织方式与学术表达风格，系统学习并提炼自**葛翔教授（贵州大学）课题组**的以下代表性研究论文（通讯作者以 `*` 标注）：

### 1. *Advanced Materials* (2022) — 旗舰材料期刊叙事范式
*DOI：[`10.1002/adma.202206797`](https://doi.org/10.1002/adma.202206797)*

- **完整引文**：**X. Ge**, S. Cao, Z. Lv, Z. Zhu, Y. Tang, H. Xia, H. Zhang, J. Wei, W. Zhang, Y. Zhang, Y. Zeng, X. Chen, "Mechano-Graded Electrodes Mitigate the Mismatch between Mechanical Reliability and Energy Density for Foldable Lithium-Ion Batteries," *Advanced Materials*, **2022**, *34*, 2206797.
- **提炼范式**：旗舰顶刊宏观立意、定量品质因子（FOM）权衡解耦与力-电多物理场耦合叙事。

### 2. *Energy Storage Materials* (2021) — 能源材料长文范式
*DOI：[`10.1016/j.ensm.2020.12.031`](https://doi.org/10.1016/j.ensm.2020.12.031)*

- **完整引文**：X. Yan, T. Li, Y. Xiong, **X. Ge**\*, "Synchronized ion and electron transfer in a blue T-Nb₂O₅₋ₓ with solid-solution-like process for fast and high volumetric charge storage," *Energy Storage Materials*, **2021**, *36*, 213–221.
- **提炼范式**：能源材料长文结构布局、精准概念凝练（"geometrical nano effect"）及原位 XRD/TEM 贯通半电池到全器件的严谨证据链。

### 3. *ACS Energy Letters* (2023) — 高密度快讯与物理模型驱动
*DOI：[`10.1021/acsenergylett.3c00453`](https://doi.org/10.1021/acsenergylett.3c00453)*

- **完整引文**：X. Yan, Y. He, X. Liu, S. Jing, J. Guan, W. Gao, S. Ray, Y. Xiong, T. Li, **X. Ge**\*, "Deterministic Effect of the Solid-State Diffusion Energy Barrier for a Charge Carrier on the Self-Discharge of Supercapacitors," *ACS Energy Letters*, **2023**, *8*(5), 2376–2384.
- **提炼范式**：高密度快讯节奏控制、物理模型驱动的机理剖析（固态扩散能垒决定自放电行为）与高度凝练的英文句式。

### 4. *Journal of Energy Chemistry* (2023) — 定量描述符与严格对照
*DOI：[`10.1016/j.jechem.2023.05.019`](https://doi.org/10.1016/j.jechem.2023.05.019)*

- **完整引文**：S. Jing, X. Yan, Y. Xiong, T. Li, J. Xiong, T. Hu, Z. Wang, L. Lou, **X. Ge**\*, "Regulating the synergy coefficient of composite materials for alleviating self-discharge of supercapacitors," *Journal of Energy Chemistry*, **2023**, *84*, 34–40.
- **提炼范式**：能源化学长文论证逻辑、定量描述符构建（协同系数）与严格单一变量对照设计。

### 5. *Journal of Energy Storage* (2026) — 共轭器件构型与机理诊断
*DOI：[`10.1016/j.est.2026.123010`](https://doi.org/10.1016/j.est.2026.123010)*

- **完整引文**：X. Liu, C. Chen, H. Ren, Y. Long, Q. Guo, L. Yang, **X. Ge**\*, "Suppressing self-discharge of vanadium based Na-supercapacitor based on conjugated device configuration," *Journal of Energy Storage*, **2026**, *172*, 123010.
- **提炼范式**：共轭预钠化 V₂O₅ 钠离子超级电容器器件构型、Conway 自放电扩散/活化机制诊断与标准化电化学表征写作规范。

---

使用时请注明 GEMScript、版本及实际引用的论文。自有代码采用 [MIT](LICENSE)，自有文档采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。第三方材料适用各自授权，见[许可说明](NOTICE.md)。

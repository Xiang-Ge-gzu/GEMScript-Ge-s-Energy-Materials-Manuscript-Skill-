# GEMScript · Ge’s Energy & Materials Manuscript Skill

[English](README.md) · [简体中文](README_zh.md)

**能源材料与电化学论文写作工具**。从中文口述、英文草稿或实验笔记出发，逐段核对中文原意、初版英文和课题组风格终稿。

[开始写作](ge-lab-writing/SKILL.md) · [查看训练资料](training/) · [单文件指南](跨平台写作指南.md) · [下载](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/tag/v1.1.0)

[快速开始](#start) · [项目框架](#architecture) · [技能索引](#skills) · [校准与复核](#training) · [贡献](#credits) · [参考文献](#papers)

<a id="start"></a>

## 快速开始

**对话平台**　下载 [Markdown 指南](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.0/GEMScript-Guide-v1.1.0.md)，上传到 ChatGPT 项目、Claude 项目或 Gemini Gem 的知识库。在 DeepSeek、Kimi 等支持附件的对话里也可直接上传。若平台不支持 Markdown，粘贴指南正文。新会话没有共享知识库时需重新提供。

**本地助手**　下载 [写作技能包](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.0/GEMScript-Skill-v1.1.0.zip)，解压后复制整个 ge-lab-writing 文件夹，保留 references。下列路径相对于论文项目根目录。其他三个技能从本仓库对应目录单独获取。

| 工具 | 文件入口 | 调用 |
|---|---|---|
| Codex | `.agents/skills/ge-lab-writing/SKILL.md` | `$ge-lab-writing` |
| Claude Code | `.claude/skills/ge-lab-writing/SKILL.md` | `/ge-lab-writing` |

**试写一段**（模拟数据）

> 按 GEMScript 写结果段，给出三版对照。同一条件下，对照组容量保持率为 82%，改性组为 91%。原因还没有验证。

| 中文整理稿 | 初版英文 | 最终英文稿 |
|---|---|---|
| 相同条件下，对照组和改性组的容量保持率分别为 82% 和 91%。机理尚未验证。 | Under identical conditions, capacity retention was 82% for the control and 91% for the modified sample. The mechanism remains unverified. | Under identical conditions, the modified sample retained 91% of its capacity, 9 percentage points more than the control (82%). The mechanism remains unverified. |

差值为 9 个百分点。两版英文都应保留机理的不确定性。长文按三个完整区块交付。投稿前提供目标期刊、稿型和投稿阶段，并核对最新作者指南。

<a id="architecture"></a>

## 项目框架与初稿来源

**ge-lab-writing 的第一版英文翻译借鉴了 [nature-skills 的 nature-writing](https://github.com/Yuan1z0825/nature-skills/tree/main/skills/nature-writing) 和 [Scientific Agent Skills 的 scientific-writing](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/scientific-writing)。** 前者指导章节组织与论证顺序，后者用于核查证据、术语和不确定性。项目将这些方法整理为[本地流程](ge-lab-writing/references/workflow.md)，无需安装上游程序。随后依据 ge老师的改稿记录与分章统计完成个性化润色。

```mermaid
flowchart TD
 A["口述、笔记或草稿"] --> B["ge-lab-writing · 整理原意"]
 B --> C["nature-writing · 组织论证"]
 C --> D["scientific-writing · 证据审校与英文初稿"]
 D --> E["课题组风格润色"]
 T["training · 分章语料与改稿对照"] --> E
 E --> F["三版对照与作者复核"]
 G["全文规划"] -.-> B
 H["绘图与图文自查"] -.-> F
```

<a id="skills"></a>

## 技能索引

| 入口 | 适用任务 | 示例请求 |
|---|---|---|
| [ge-lab-writing](ge-lab-writing/) | 主要写作入口，含 SI、图注和投稿信 | 将这段口述改成摘要，保留测试条件。 |
| [energy-materials-paper-writing](#paper-writing) | 全文布局、期刊体裁和章节衔接 | 结合五张主图安排结果段顺序。 |
| [逻辑自查](#logic-review) | 查证据缺口、图文矛盾和审稿风险 | 标出图 3 无法支持的结论。 |
| [origin-scientific-plotting](#origin-plotting) | OriginPro 绘图，自动化需要 Windows、OriginPro 和 Python COM 环境 | 对照列名与单位绘制 CV 曲线。 |

[投稿信](ge-lab-writing/references/cover-letter.md) · [改稿规则](ge-lab-writing/references/ge-style.md) · [英文表达](ge-lab-writing/references/english-patterns.md) · [加权偏好](ge-lab-writing/references/weighted.md)

<a id="paper-writing"></a>

### 01 · 能源材料论文写作

[energy-materials-paper-writing/SKILL.md](energy-materials-paper-writing/SKILL.md)

**有了主图，如何把结果组织成一篇论文？** 这项技能适合规划全文、调整章节顺序和准备投稿。若只需将一段中文改成课题组风格的英文，可直接使用 [ge-lab-writing](ge-lab-writing/)。

1. **提供材料**　目标期刊与稿型、核心问题、主图及图注、实验条件、对照样品和主要数据。
2. **安排论证**　从引言中的研究缺口出发，为每组图明确要回答的问题、直接观察、可能解释和可支持的结论。方法部分单列复现实验所需的条件。
3. **交付与自检**　按需提供提纲、单节或英文全文，核对术语、时态、文献比较口径及结论边界。技能内的篇幅建议以目标期刊最新要求为准。

> 示例：计划投 Energy Storage Materials。请根据图 1–5 先列结果段提纲，每张图写出能支持的主张和仍缺的对照。确认后再写摘要。

<a id="logic-review"></a>

### 02 · 逻辑自查与图文核对

[逻辑自查/SKILL.md](逻辑自查/SKILL.md)

**当正文说“证明了机制”时，图中究竟测到了什么？** 提交前可把结果段、图表、图注、对应方法和 SI 一起交给这项技能。缺失原图时，只能核查已提供的文字和数据。

审查覆盖物理化学合理性、段落推理、图文与跨章节一致性、审稿人可能的质疑、科研英语及交付格式。每次逐段审查按三部分返回。

- **问题清单**　按严重程度定位问题；无问题时标明通过。
- **双语修订**　每段修订英文后紧跟对应中文。
- **作者确认项**　列出需核实的数据、机制解释和应同步修改的图面标注。

> 示例：请核对图 3、表 S2 与第 2.3 节中的质量归一化基准。若电极质量和活性物质质量混用，请标出受影响的比较，不要自行换算缺失数据。

<a id="origin-plotting"></a>

### 03 · OriginPro 科研绘图

[origin-scientific-plotting/SKILL.md](origin-scientific-plotting/SKILL.md)

**从原始数据生成可编辑图表。** 实际绘图需要可访问本地文件的 Windows 环境、OriginPro、Python 和 pywin32。技能通过 COM 和 LabTalk 操作 OriginPro。普通聊天窗口可用于规划图表或编写脚本。

| 场景 | 需要提供 | 输出与核验 |
|---|---|---|
| 拉曼光谱 | 波数、强度、基线区间及有依据的峰位约束 | 检查背景扣除与分峰依据，按需生成正文局部图、SI 宽区间验证图和拟合汇总表。 |
| LSV 稳定窗口 | 电位、电流、参比电极、单位及判定阈值 | 核对列映射与阈值交点，绘制主图和局部放大图。 |

默认交付可编辑的 `.opju` 项目。需要 PNG 或 TIF 时请指定格式、尺寸及分辨率。修改已有项目时先备份，复核数据列、坐标、单位、图例和文字重叠。

> 示例：请用所附 LSV 数据绘制主图并放大阈值附近区域。沿用模板配色，保留原始工作表，另存为 LSV_review.opju，并导出 600 dpi TIF。

<a id="training"></a>

## 训练资料与复核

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

[清洗包](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.0/GEMScript-Training-v1.1.0.zip) 支持复算。原件作为独立附件存放在 [v1.1.0](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/tag/v1.1.0)，按[文件索引](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.0/GEMScript-Originals-Index.csv)定位，复用前核对授权。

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

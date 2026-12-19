# xliu103 工作区 · GEMScript 三联技能套组

> **面向电化学储能与材料科学的 AI Agent Skills 技能库**：集 OriginPro 自动化科研绘图、顶刊英文论文撰写与魔鬼审稿人级逻辑/图文自查于一体，由 [@xliu103](https://github.com/xliu103) 维护。

[![Project](https://img.shields.io/badge/Project-GEMScript-1d4ed8.svg)](#关于项目)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-3%20Skills-0284c7.svg)](#技能总览)
[![Domain](https://img.shields.io/badge/Domain-电化学储能与材料科学-0f766e.svg)](#核心学习与提炼文献源葛翔教授课题组代表作)
[![OriginPro](https://img.shields.io/badge/OriginPro-COM%20%2B%20LabTalk-ea580c.svg)](#3-origin-scientific-plotting)
[![License: MIT](https://img.shields.io/badge/License-MIT-16a34a.svg)](#开源协议)

[English](README.md) · **简体中文** · [维护交接手册](HANDOVER.md) · [返回开发版首页](../../README_zh.md)

---

## 关于项目

**GEMScript**（*Ge's Energy & Materials Manuscript (Skill)*）是一套面向**电化学储能与材料科学**研究者的开源模块化 **AI Agent Skills 技能库**，覆盖二次电池、超级电容器、电解液调控、电极工程、自放电机理与插层赝电容等核心研究方向。

区别于泛化的通用学术写作提示词，GEMScript 将**贵州大学葛翔教授课题组**多篇高水平代表作的论文范式与实操经验，沉淀为可执行、可复用的 `SKILL.md` 规范：

- **顶刊领域范式沉淀**：直接提炼自 *Adv. Mater.*、*Energy Storage Mater.*、*ACS Energy Lett.*、*J. Energy Chem.* 与 *J. Energy Storage* 等已发表代表作的章节蓝图、证据链与学术英语纪律。
- **先读图、后审稿的法医严谨性**：在改写正文前强制核验原始图表、SI 数据表、单位规范与物理/热力学边界，从源头杜绝“凭空猜测”与“AI 腔套话”。
- **可复现的自动化科研绘图**：基于 Python `win32com` + LabTalk 自动化驱动 OriginPro (`.opju`) 数据处理与出版级组图，内置自动备份与 8 项交付前视觉核验清单。

---

## 工作流总览

```mermaid
flowchart LR
    A["原始实验数据与 .opju 文件"] --> B["origin-scientific-plotting<br/>基线扣除、分峰拟合、LSV/CV/GCD/Ragone 与局部放大图"]
    B --> C["energy-materials-paper-writing<br/>期刊体裁适配、六阶段证据链、顶刊学术英语风格"]
    C --> D["逻辑自查<br/>六维度魔鬼审稿人审校、图文核对与去 AI 套话润色"]
    D -- "发现图文 / 数据不一致" --> B
    D -- "全部核验通过" --> E["可投稿级正文、SI 与 Origin 出版级图表"]
```

---

## 技能总览

| 技能名称 | 规范文件 | 核心定位 | 典型触发场景 |
| :--- | :--- | :--- | :--- |
| **Energy & Materials Paper Writing** | [`energy-materials-paper-writing/SKILL.md`](./energy-materials-paper-writing/SKILL.md) | 储能与材料英文论文全流程构思、撰写与期刊风格润色 | 撰写或打磨大纲、Abstract、Introduction、Results & Discussion、Conclusions，精准适配 *Adv. Mater.*、*Energy Storage Mater.*、*J. Energy Chem.*、*ACS Energy Lett.* 与 *J. Energy Storage* |
| **逻辑自查** | [`逻辑自查/SKILL.md`](./逻辑自查/SKILL.md) | 魔鬼审稿人级逐段科学逻辑审查、图文法医核对与去 AI 润色 | 逐段排查过度推论、物理/热力学漏洞、段落失衡、审稿雷区，并输出中英对照修改版 |
| **Origin Scientific Plotting** | [`origin-scientific-plotting/SKILL.md`](./origin-scientific-plotting/SKILL.md) | 基于 Python + `win32com` + LabTalk 的 OriginPro (`.opju`) 自动化数据处理与出版级绘图 | 拉曼线性基线扣除与宽区间多峰拟合、LSV/CV/GCD/EIS/Ragone 绘图、局部放大双图层（Inset）排版、图例与命名规范化 |

---

## 核心技能亮点

### 1. `energy-materials-paper-writing`
*指南文件：[`energy-materials-paper-writing/SKILL.md`](./energy-materials-paper-writing/SKILL.md)*

- **期刊体裁精准适配**：区分旗舰材料类期刊（*Adv. Mater.*）、能源化学长文（*Energy Storage Mater.*, *J. Energy Chem.*, *J. Energy Storage*）及高密度快讯（*ACS Energy Lett.*）的叙事节奏与篇幅配置。
- **经过验证的章节蓝图**：
  - **Abstract**：6 步递进式漏斗结构（150–220 词）。
  - **Introduction**：3–4 段倒金字塔结构，以定量“权衡 / 解耦”矛盾切入（杜绝按作者流水账式文献罗列）。
  - **Results & Discussion**：6 阶段完整证据链（`理论模型 → 模拟计算 → 合成与对照一致性 → 半电池诊断 → 全器件与机理验证 → 标准化对标与实际应用演示`）。
  - **Conclusion**：单段 4 步收束（120–180 词）。
- **语言纪律与投稿自检**：明确功能性时态分配、主被动语态比例、句长节奏（平均 20–26 词）、18 条核心写作铁律及 8 项投稿前终检清单。

### 2. `逻辑自查`
*指南文件：[`逻辑自查/SKILL.md`](./逻辑自查/SKILL.md)*

- **先读图、后审稿的法医工作流**：在审查正文前强制先核验主图、SI 附图、拟合数据表及前文定义，彻底杜绝“文不对图、数据打架”。
- **六大审查维度**：
  - **物理与热力学严谨性**：严查概念越界、无实测依据的“凭空猜测”（如未测流变却断言黏度、未测表征却推断 CEI/SEI）以及对称热力学自相矛盾。
  - **结构自立与叙事流**：确保每段只服务一个清晰子论点、主次篇幅均衡（核心机理详写、辅助信息入 SI）、段间过渡闭环无断层。
  - **图文法医级一致性**：逐项校验曲线颜色、图例归属、单位规范（`m` vs. `M`、`μA` vs. `mA`、`Voltage` vs. `Potential`）、R² 数值、子图顺序与“幽灵方法”。
  - **审稿雷区预判与前置防御**：统一电极/电解液命名、核查负值结合能的数学不等号方向，并为高频审稿质疑预埋一句式防线。
  - **去 AI 套话与顶刊化润色**：清除戏剧化套话、高频副词拐杖（`Crucially,`、`Notably,`、`Remarkably,`）以及段首重复的 `To + 动词` 句式。
  - **标准化交付协议**：输出按严重程度分级的问题清单、中英对照精修段落，并在回写正式稿前列出需作者确认的事项。

### 3. `origin-scientific-plotting`
*指南文件：[`origin-scientific-plotting/SKILL.md`](./origin-scientific-plotting/SKILL.md)*

- **安全无损自动化**：修改源 `.opju` 前自动备份，所有中间数据隔离在临时工作区，生成预览图目视核验，并通过 `atexit` 彻底释放 COM 句柄防止后台残留 `Origin64.exe` 锁死文件。
- **实战总结的 COM 与 LabTalk 铁律**：一维逐列写入杜绝转置 Bug、显式设定 X/Y 列属性、严格遵循短名规范、出版级 Arial 加粗封闭四边框、原生图例零重叠对齐、半透明峰面积填充以及无碰撞双图层局部放大 Inset。
- **两大标准化管线**：
  - **管线 A（拉曼分峰）**：宽区间线性基线锚定 + 多峰 Pseudo-Voigt/Gaussian 同步拟合 + 正文主图与 SI 验证图双交付。
  - **管线 B（LSV / 电化学窗口）**：扫描区间法医核对、正向扫描提取、统一命名与配色方案、主图 + 局部放大图精准排版。
- **交付终检**：保存最终 `.opju` 前执行 8 项视觉与数据核验清单。

---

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

## 工作区目录结构

```text
contributors/xliu103/
├── HANDOVER.md
├── README.md
├── README_zh.md
├── energy-materials-paper-writing/
│   └── SKILL.md
├── origin-scientific-plotting/
│   └── SKILL.md
└── 逻辑自查/
    └── SKILL.md
```

---

## 快速开始

### 1. 安装技能

克隆仓库后，将 `contributors/xliu103/` 下的三个独立技能文件夹（`energy-materials-paper-writing/`、`逻辑自查/`、`origin-scientific-plotting/`）复制到 AI 编程助手的技能根目录（例如 `~/.gemini/config/skills/` 或工作区 `.agents/skills/`），保持 `<skills-root>/<skill-name>/SKILL.md` 层级结构即可自动识别：

```bash
git clone https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-.git
```

### 2. 环境依赖

- **`energy-materials-paper-writing` 与 `逻辑自查`**：无需任何外部软件依赖，支持 `SKILL.md` 规范的 AI Agent 均可开箱即用。
- **`origin-scientific-plotting`**（*仅限 Windows*）：
  - 已安装并注册 COM 服务的 **OriginPro**
  - Python 3.8+ 并安装以下依赖：
    ```bash
    pip install pywin32 numpy scipy
    ```

---

## 使用示例

安装完成后，AI Agent 会根据你的任务意图自动匹配激活相应技能，也可以通过提示词显式指定：

- **撰写或润色论文章节**（`energy-materials-paper-writing`）：
  > “调用 `energy-materials-paper-writing`，对照 *Energy Storage Materials* 风格，基于 Fig. 1 和 Fig. 2 撰写 3.1 节，严格遵循六阶段证据链。”
- **执行魔鬼审稿人级自查**（`逻辑自查`）：
  > “使用 `逻辑自查` 对第三章全文进行严格审校：逐句核对主图、SI 数据与文献支撑，指出所有凭空猜测或逻辑断层，并给出中英对照修改版。”
- **自动化 OriginPro 绘图**（`origin-scientific-plotting`）：
  > “使用 `origin-scientific-plotting` 对 `Raman.opju` 执行线性基线扣除和 4 峰 Gaussian O–H 分峰拟合，生成主图和 SI 验证图并标注 R²，修改前先自动备份原文件。”
- **全流程联合调用**：
  > “先用 `origin-scientific-plotting` 核对并重绘 `.opju` 中的 LSV 与 Ragone 图，再用 `energy-materials-paper-writing` 将最新定量数据同步写入结果与讨论，最后调用 `逻辑自查` 做全稿终审。”

---

## 自定义与贡献

每个技能均由包含 YAML 元数据头（`name`、`description`）的独立 `SKILL.md` 文件定义：

1. 可直接编辑任意 `SKILL.md`，补充课题组专属的样品命名规则、目标期刊排版习惯或新的 Origin LabTalk 绘图模板。
2. 提交 PR 或扩展新技能时，请确保规则具备通用性，切勿硬编码未发表的论文数据或本机私有绝对路径。

---

## 引用方式

如果 **GEMScript** 对你的论文撰写、逻辑审校或科研绘图流程有所帮助，欢迎在项目或致谢中提及本仓库，并引用上文所列的葛翔教授课题组相关代表论文：

```bibtex
@misc{gemscript2026,
  title  = {GEMScript: Ge's Energy \& Materials Manuscript (Skill)},
  author = {Ge Research Group, Guizhou University},
  year   = {2026},
  howpublished = {\url{https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-}}
}
```

---

## 开源协议

本项目自有代码基于 [MIT License](../../LICENSE) 开源，自有文档采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，详见根目录 [NOTICE.md](../../NOTICE.md) 与 [AGENTS.md](../../AGENTS.md)。

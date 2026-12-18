# GEMScript 项目交接与维护手册（Maintainer Handover Guide）

> **适用对象**：接手本项目的课题组后续维护者，以及新会话中读取本仓库的 AI Coding Agent。  
> **阅读顺序建议**：先通读本文件（`HANDOVER.md`），再浏览 `README_zh.md` / `README.md`，随后按需深入阅读三个技能目录中的 `SKILL.md`。读完即可完整掌握项目背景、已落地的工程决策、必须严守的红线及后续迭代维护流程。

---

## 一、项目背景与定位

- **项目名称**：**GEMScript** — *Ge's Energy & Materials Manuscript (Skill)*
- **所属课题组**：贵州大学葛翔教授课题组（Ge Research Group, Guizhou University）
- **核心目标**：面向**电化学储能与材料科学**科研写作场景，沉淀一套可复用、可演进、可直接被 AI Agent 调用的标准化 `SKILL.md` 技能库，打通“**OriginPro 自动化数据处理与绘图 → 顶刊英文论文构思与撰写 → 魔鬼审稿人级逻辑与图文自查**”全链路闭环。
- **核心设计哲学**：
  1. **真实代表作驱动，拒绝泛化模板**：所有写作框架与语言规范均抽象提炼自课题组已公开发表的 5 篇代表作（严格遵循“只提炼抽象结构与风格规律，不抄袭原句”原则）。
  2. **“写”与“审”职责分离**：刻意将 `energy-materials-paper-writing`（作者视角：搭框架、写初稿）与 `逻辑自查`（魔鬼审稿人视角：先读图后挑刺、查热力学与图文硬伤、去 AI 套话）拆为两个独立技能，避免单一提示词产生“自我讨好”盲区。
  3. **先修数据与图，再定稿正文**：将实战中踩坑验证过的 Python + Origin COM (`win32com`) + LabTalk 绘图工程规范独立沉淀为 `origin-scientific-plotting`，从源头根治曲线错位、基线与邻峰干扰、图例碰撞及后台进程锁死问题。
  4. **公开技能库与私有科研数据严格物理隔离**：本仓库仅存放脱敏后的通用方法论与自动化规范，**绝不存放任何未发表论文正文、原始实验数据、`.opju`/`.docx` 文件或个人本地路径**。

---

## 二、当前版本状态与文件总览（`v1.0.0` 发布就绪基线）

当前仓库根目录位于技能目录（例如 `~/.gemini/config/skills/`），已完整完成 `v1.0.0` 上线前的全部文档、协议、防误传与脱敏核验：

```text
GEMScript/
├── .gitattributes                         # 统一跨平台 LF 换行符，消除 Windows CRLF 噪声
├── .gitignore                             # 科研数据防误传护栏（默认屏蔽 .opju/.docx/.xlsx/.pdf/.csv/.txt/备份/临时图）
├── HANDOVER.md                            # 本交接与维护手册
├── LICENSE                                # 标准 MIT License（Ge Research Group, Guizhou University）
├── README.md                              # 英文主文档（GitHub 默认首页，与中文版通过顶部链接互跳）
├── README_zh.md                           # 简体中文完整镜像文档
├── energy-materials-paper-writing/
│   └── SKILL.md                           # 技能 1：英文论文架构、期刊体裁适配、18 条规则与 8 项终检
├── origin-scientific-plotting/
│   └── SKILL.md                           # 技能 2：OriginPro COM + LabTalk 自动化修图规范与双标准管线
└── 逻辑自查/
    └── SKILL.md                           # 技能 3：先读图后审稿的 6 维度魔鬼审校与去 AI 润色协议
```

### 已完成的历史关键决策（维护者务必了解，避免走回头路）

| 决策项 | 当前落地状态 | 背后原因 |
| :--- | :--- | :--- |
| **双文件双语 README** | 拆分为 `README.md`（英）+ `README_zh.md`（中），顶部一键互跳 | 单文件堆叠双语会导致所有章节标题降级（`H2→H3→H4`），视觉层级变扁；双文件结构既符合 GitHub 开源惯例，又保留清晰的 `H1 → H2 → H3` 卡片式排版。 |
| **严格 5 篇文献溯源** | 全库仅标注实际提供全文并提炼学习的 **5 篇葛翔教授课题组代表作** | 早期草稿曾顺带提及未提供原文的同类期刊（AFM / Nano Lett. / CEJ），经核查已彻底删除。**严禁凭空添加未实际学习过的期刊名或参考文献**。 |
| **全库保密脱敏** | 三个 `SKILL.md` 中的示例已全部替换为通用占位符（如 `Base-AddA`、`S1`） | 防止课题组未发表体系名称、实验室样品代号或本机绝对路径随公开仓库外泄。 |
| **安全 `.gitignore`** | 默认屏蔽 `.opju/.opj/.docx/.xlsx/.pdf/.ris/.csv/.txt` 等科研常见文件（仅放行 `requirements.txt`） | 防止维护者在技能目录附近临时测试脚本或论文时，通过 `git add .` 误将未发表科研资料推上 GitHub。 |

### 首次推送 GitHub 前唯一待办项（Launch Checklist）
在执行首次 `git push` 前，请完成以下 3 项（均无需改动技能正文）：
1. **正式 GitHub 仓库地址已锁定**：`https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-`（`README.md` 与 `README_zh.md` 中的 `git clone` 与 `BibTeX` 链接均已同步完成）。
2. **填写 GitHub 右侧栏 About 信息**：
   - **Description（双语精简版，166 字符）**：
     `GEMScript: AI Agent Skills for energy & materials manuscript writing, logic auditing & OriginPro plotting (Xiang Ge's group) | 能源材料论文写作、逻辑自查与Origin绘图技能库`
   - **Topics**：
     `agent-skills`, `scientific-writing`, `electrochemistry`, `energy-storage`, `materials-science`, `supercapacitors`, `batteries`, `originpro`, `academic-writing`, `ai-agent`
3. **推送前核验 `git status`**：确认暂存区仅包含上述 9 个白名单文件，无任何 `.opju`/`.docx`/图片/临时脚本混入。

---

## 三、已验证的 5 篇核心学习文献源（严禁随意改动或臆造）

当前 `energy-materials-paper-writing`、`README.md` 与 `README_zh.md` 中的期刊体裁与文献源严格一一对应以下 5 篇代表作（通讯作者以 `*` 标注）：

1. **X. Ge**, S. Cao, Z. Lv, Z. Zhu, Y. Tang, H. Xia, H. Zhang, J. Wei, W. Zhang, Y. Zhang, Y. Zeng, X. Chen, "Mechano-Graded Electrodes Mitigate the Mismatch between Mechanical Reliability and Energy Density for Foldable Lithium-Ion Batteries," *Advanced Materials*, **2022**, *34*, 2206797. DOI: `10.1002/adma.202206797`
2. X. Yan, T. Li, Y. Xiong, **X. Ge**\*, "Synchronized ion and electron transfer in a blue T-Nb₂O₅₋ₓ with solid-solution-like process for fast and high volumetric charge storage," *Energy Storage Materials*, **2021**, *36*, 213–221. DOI: `10.1016/j.ensm.2020.12.031`
3. X. Yan, Y. He, X. Liu, S. Jing, J. Guan, W. Gao, S. Ray, Y. Xiong, T. Li, **X. Ge**\*, "Deterministic Effect of the Solid-State Diffusion Energy Barrier for a Charge Carrier on the Self-Discharge of Supercapacitors," *ACS Energy Letters*, **2023**, *8*(5), 2376–2384. DOI: `10.1021/acsenergylett.3c00453`
4. S. Jing, X. Yan, Y. Xiong, T. Li, J. Xiong, T. Hu, Z. Wang, L. Lou, **X. Ge**\*, "Regulating the synergy coefficient of composite materials for alleviating self-discharge of supercapacitors," *Journal of Energy Chemistry*, **2023**, *84*, 34–40. DOI: `10.1016/j.jechem.2023.05.019`
5. X. Liu, C. Chen, H. Ren, Y. Long, Q. Guo, L. Yang, **X. Ge**\*, "Suppressing self-discharge of vanadium based Na-supercapacitor based on conjugated device configuration," *Journal of Energy Storage*, **2026**, *172*, 123010. DOI: `10.1016/j.est.2026.123010`

---

## 四、维护必须严守的四条红线（Repository Invariants）

任何人工修改或 AI Agent 自动更新，在提交（Commit / PR）前必须满足以下四条硬约束：

1. **零未发表信息泄露（Confidentiality Gate）**
   - 严禁写入任何未发表体系名称、具体配方比例、未公开实验数据、实验室样品代号、个人绝对路径（如 `C:\Users\...`）或个人邮箱/云盘链接；
   - 每次提交前务必运行脱敏扫描（见第六节命令）。
2. **100% 文献与功能可溯源（Zero-Hallucination Gate）**
   - 只有当新论文全文被实际导入并完成结构提炼后，才可将其对应期刊与完整引文加入 `SKILL.md` 及中英 `README`；
   - 引文的作者、年份、卷期、页码/文章号与 DOI 必须从原始 PDF 逐字核对，严禁凭记忆补全。
3. **中英文文档与规范同步（Parity Gate）**
   - 只要改动了任意 `SKILL.md` 的核心功能、新增了技能或新增了文献源，必须同步更新 `README.md` 与 `README_zh.md`，保持标题层级（`H1 → H2 → H3`）与卡片格式一致；
   - 每个 `SKILL.md` 顶部必须保留合法的 YAML Frontmatter（`name` 与 `description` 字段完整，避免破坏 AI Agent 的自动发现机制）。
4. **Origin 与 Word 自动化安全原则不可削弱（Safety Gate）**
   - 扩展 `origin-scientific-plotting/SKILL.md` 时，不得删除“修改前自动备份”“1D 逐列 `SetData` 写入”“`app.Load(path, False)`”“`atexit` 清理 COM 进程”及“交付前 8 项视觉核验”五项底层安全约束；
   - 维护 `逻辑自查/SKILL.md` 与 `energy-materials-paper-writing/SKILL.md` 时，必须保留「`.docx` 安全回写与 OOXML 校验铁律」（严禁裸 `ElementTree.tostring()` 丢弃原 `<w:document>` 命名空间声明或引入 `ns\d+:` 前缀导致 Word 弹窗报错）。

---

## 五、分场景维护与迭代标准作业流程（SOP）

### 场景 A：课题组发表新代表作 → 更新 `energy-materials-paper-writing`
1. **输入准备**：收集新发表论文的正式版 PDF（必须是已发表/公开文献）。
2. **抽象提炼（严禁抄袭）**：仅提取该期刊的标题层级、Experimental 位置、Figure 1 定位、论证逻辑链与句式/过渡特点（不得复制超过 15 个连续词的原文）。
3. **同步改动清单**：
   - 更新 `energy-materials-paper-writing/SKILL.md` 第 2 节「目标期刊体裁适配指南」及对应规则；
   - 在 `README.md` 与 `README_zh.md` 的「Representative Literature Sources / 核心学习与提炼文献源」中按统一卡片格式追加经原文核对的完整引文与 DOI；
   - 同步更新本交接文档第三节文献源列表。

### 场景 B：收到真实审稿人意见 → 反哺更新 `逻辑自查`
1. **问题抽象化**：将审稿人提出的具体质疑（如机制边界、表征缺口、单位口径、控制变量争议）脱敏并抽象为**通用排雷规则**（去除具体材料与样品代号）。
2. **归类写入 `逻辑自查/SKILL.md`**：
   - 物理/热力学漏洞或超证据断言 → 写入**维度 1**；
   - 段落逻辑与主次失衡 → 写入**维度 2**；
   - 图表/单位/拟合口径错配 → 写入**维度 3**；
   - 高频审稿追问与前置一句式封堵 → 写入**维度 4**；
   - 语言表达与 AI 套话问题 → 写入**维度 5**。
3. **后续规划**：可在本技能内新增「审稿意见回复（Response to Reviewers）结构化模块」，覆盖大修返稿阶段。

### 场景 C：新增常用科研绘图类型 → 扩展 `origin-scientific-plotting`
1. **实战验证先行**：先在本地临时目录（`scratch/`）用真实 `.opju` 跑通完整的 Python + `win32com` + LabTalk 脚本，并经 `expGraph` 视觉核验无文字碰撞、无数据截断。
2. **提炼脱敏工作流**：将脚本中验证通过的参数模式（坐标轴配置、拟合模型、图层布局、注意事项）提炼为「工作流 C / D ...」写入 `origin-scientific-plotting/SKILL.md` 第 3 节（确保示例命名全部脱敏为 `Sample-A / Base` 等通用代号）。
3. **优先推荐扩展方向**：
   - **工作流 C**：EIS（Nyquist / Bode 图与等效电路拟合及高频区局部放大 Inset）；
   - **工作流 D**：Ragone 图（双对数坐标、多篇文献对比数据点与区域阴影标注）；
   - **工作流 E**：XRD 堆叠对比图（含底栏标准 PDF 卡片竖线）；
   - **工作流 F**：FTIR / XPS 基线扣除与多峰分峰拟合。

### 场景 D：新增独立技能模块（例如 `response-to-reviewers`）
1. 在仓库根目录创建 `<skill-name>/SKILL.md`，顶部包含标准 YAML Frontmatter（`name`、`description`）。
2. 同步更新 `README.md` 与 `README_zh.md` 中的徽章计数（`3 Skills` → `4 Skills`）、Mermaid 流程图、技能总览表、技能亮点与仓库目录树。
3. 更新本文件（`HANDOVER.md`）的仓库文件清单。

---

## 六、提交前自检清单与快捷命令

每次维护更新准备提交（Commit / Release）前，请依次完成以下核查：

1. **关键词脱敏复扫**（Windows PowerShell 示例，可根据近期在研课题补充自定义敏感词）：
   ```powershell
   Select-String -Path '*.md','*\SKILL.md' -Pattern 'C:\\Users|Desktop|@gmail\.com|@qq\.com|未发表关键词1|样品代号1'
   ```
   确认返回为空（或仅为无害英文单词子串）。
2. **YAML Frontmatter 与链接完整性检查**：
   - 确认每个 `SKILL.md` 以 `---` 开头并包含 `name:` 与 `description:`；
   - 确认 `README.md` 与 `README_zh.md` 中的相对路径链接（如 `./energy-materials-paper-writing/SKILL.md`）准确无死链。
3. **Git 状态核验**：
   ```powershell
   git status
   git diff --stat
   ```
   确认无 `.opju`、`.docx`、`.pdf`、`.csv`、临时 PNG 或大体积二进制文件进入暂存区。
4. **版本管理建议**：
   - 遵循语义化版本号：`v1.0.0`（初始发布）→ `v1.1.0`（新增绘图工作流或审稿回复模块）→ `v1.1.1`（规则微调与勘误）；
   - 建议从 `v1.1.0` 起新增 `CHANGELOG.md` 记录每次迭代的增删要点，便于导师快速审阅演进脉络。

---

## 七、新 AI Agent 快速接手提示词（可直接复用）

当你开启一个新的 AI 对话窗口准备维护或升级 `GEMScript` 时，可直接发送以下提示词让新 Agent 零成本接管上下文：

> “请先阅读当前技能仓库根目录下的 `HANDOVER.md`、`README_zh.md` 以及三个子目录中的 `SKILL.md`。严格遵循 `HANDOVER.md` 第四节的四条红线（零未发表信息泄露、100% 文献可溯源、中英 README 同步、Origin 安全约束不削弱）。接下来我需要完成的维护任务是：【填写本次更新内容】。”

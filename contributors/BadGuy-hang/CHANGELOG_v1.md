# 历史版本更新记录归档（v1.0.0 – v1.1.2）

> [返回根目录渐进式改动日志](../../CHANGELOG.md) · [返回 BadGuy-hang 工作区](README_zh.md)  
> 本文件完整保留目录重构前 `v1.0.0 – v1.1.2` 的详细更新说明、架构图、上下文预算与 RAG 规划，供按需查阅。

## 1.1.2 · 2026-12-17

[更新与回归报告 / Release report](GEMScript-Report-v1.1.2.md) · [BadGuy-hang](https://github.com/BadGuy-hang) · [v1.1.2 Release](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/tag/v1.1.2)

**这次升级解决两个问题。** 一段实验步骤不需要读完整套论文写作规则。已经核实的科学结论也不应在第二次润色时被改写。v1.1.2 保留一个 `ge-lab-writing` 入口，先根据任务选择文件，再限定各阶段可以改变的内容。

[架构](#v112-architecture) · [任务路由](#v112-routing) · [章节权限](#v112-permissions) · [文件结构](#v112-files) · [上下文预算](#v112-budget) · [回归验证](#v112-tests) · [RAG 衔接](#v112-rag) · [升级范围](#v112-scope)

<a id="v112-architecture"></a>

### 1. 分层按需加载架构

v1.1.1 的常规论文路径同时读取入口、初稿与期刊流程、改稿案例、英文句型和加权偏好。v1.1.2 将原来的 6 个 Markdown 文件扩展为 15 个，缩小每次任务实际需要读取的范围。加载顺序由 [SKILL.md](ge-lab-writing/SKILL.md) 指示，依赖宿主按需读取文件。

| 层次 | 职责 | 何时停止 |
|---|---|---|
| 入口 | 识别用户要求、章节和允许的改动范围，保留事实约束与交付格式 | 仅校对或指定替换时直接处理 |
| 任务 | 选择稿件、信件或期刊格式路径 | 专项任务完成后停止 |
| 章节 | 根据当前段落功能选择一份指南，判断能否增强 | 初版核验完成且用户只要初版时停止 |
| 风格 | 冻结初版科学内容，选择等义的表达，必要时查案例 | 分别与原稿和初版核对后交付 |

```mermaid
flowchart TD
 A["SKILL.md · 识别任务"] --> B{"用户需要什么"}
 B -->|仅校对| C["原位修正"]
 B -->|信件或格式| D["对应专用指南"]
 B -->|论文翻译或起草| E["workflow.md · 核对原意与证据"]
 E --> F["当前章节规则"]
 F -->|有依据且允许| G["enhancement.md · 初版增强"]
 F -->|无需增强| H["核验并保存初版"]
 G --> H
 H -->|只要初版| I["交付初版"]
 H -->|需要终稿| J["冻结科学主张及限定"]
 B -->|初稿已定| J
 J --> K["style.md · 语言与风格"]
 L["按需查阅偏好或语言案例"] -.-> K
 K --> M{"双向核对"}
 M -->|风格改偏| K
 M -->|初版有科学错误| E
 M -->|一致| N["按用户指定格式交付"]
```

<a id="v112-routing"></a>

### 2. 根据任务选择模块

所有路径均从入口开始。表中列出额外读取的文件。一次任务内不重复读取同一文件，混合稿按段落功能切换，不扫描整个目录。

| 请求 | 读取哪些模块 | 跳过什么 |
|---|---|---|
| 只改语法、接受指定修订、替换术语 | 无 | 不扩写，不套用 Ge 风格 |
| 只排版或检查期刊要求 | `journal.md` | 不改论文内容，不猜目标刊 |
| 投稿信、返修信、逐点回复 | `cover-letter.md`，明确要求适配期刊才加读 `journal.md` | 不加载论文章节。信件仍遵守冻结规则 |
| 中文口述、混合稿、英文实质润色、按要点起草 | `workflow.md` 和当前章节，章节不明用通用流程 | 不读取无关章节或训练库 |
| 忠实直译或明确禁止扩写 | 沿用对应初版路径 | 不读取 `enhancement.md` |
| 只要初版英文 | 核验初版后结束 | 不读取风格模块 |
| 已定英文初稿，只需 Ge 风格 | 直接冻结并读 `style.md` | 不再生成初版，不追加科研内容 |
| 从原始材料只交终稿 | 内部先完成初版，再冻结并读 `style.md` | 只省略中间稿的展示 |

同义表达难以取舍时才查 `weighted.md` 的对应章节。复杂句或需解释修改理由时，按问题从 `ge-style.md` 与 `english-patterns.md` 中选一份。仅借鉴表达，不迁移案例中的材料、参数或结论。

<a id="v112-permissions"></a>

### 3. 章节权限与科研内容冻结

初版将 [nature-writing](https://github.com/Yuan1z0825/nature-skills/tree/main/skills/nature-writing) 的论证组织方法与 [scientific-writing](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/scientific-writing) 的证据审查合并到[同一本地流程](ge-lab-writing/references/workflow.md)，无需串行执行两个外部技能。下表限制的是**新增内容**，原稿已有的独立信息与必要限定仍应保留。

| 当前段落 | 研究意义 | 机理解释 | 创新性 |
|---|---|---|---|
| 题名 | 不补背景 | 不补机理 | 仅用具体设计差异体现 |
| 摘要 | 可提炼结果价值 | 限解释主要结果所需的有据一句 | 限已有对照支持的差异 |
| 引言 | 说明具体研究需求 | 仅说明设计依据 | 不虚构领域空白 |
| 实验方法、SI 操作、图注 | 禁止新增 | 禁止新增 | 禁止新增 |
| 结果 | 优先实测事实 | 作者允许且有证据时简述 | 仅陈述有对照的差异 |
| 讨论 | 可说明适用对象 | 允许有据推断，保留其他解释 | 明确比较基线 |
| 结论 | 回扣已解决的限制 | 只归纳已支持的链条 | 不引入新实验或新理论 |
| SI 独立讨论 | 限局部现象 | 须有明确依据 | 不套用摘要式贡献陈述 |
| 首次投稿信初版 | 可说明读者价值 | 仅复述有支持的内容 | 提炼稿件已有贡献 |
| **任何个性化终稿** | **禁止新增** | **禁止新增** | **禁止新增** |

**初版验收。** 逐项绑定研究对象、试剂角色、实验条件、时间、单位、数值、比较基准、引文和确定程度。独立段落不得相互借用事实。仅当用户允许、章节适用且有证据时才增强。有新增推论时，在正文外标明依据及待核项。只有现象时，不能仅通过添加 *may* 引入未经支持的解释。

**终稿验收。** 可以调整主语、搭配、句式和衔接。不能增删独立主张、改变因果关系或把预测写成事实。例如“净消耗趋近于零”不能写成“零消耗”。若语言调整引入偏差，撤回该处修改。若初版本身有误，回到初版修正两稿。用户已锁定的稿件有疑点时单列提示。

<a id="v112-files"></a>

### 4. 文件结构与维护位置

下列目录对应 v1.1.2 发布包。所有参考文件平铺在 `references/`，按职责分组说明。

```text
ge-lab-writing/
├── SKILL.md                     任务选择、事实约束、冻结与交付
└── references/
    ├── workflow.md              通用初稿及证据核对
    ├── enhancement.md           初版可选的三类增强
    ├── abstract.md              题名与摘要
    ├── introduction.md          引言
    ├── methods.md               实验与方法
    ├── results.md               结果与讨论
    ├── conclusion.md            结论
    ├── caption.md               图注与 SI 分流
    ├── style.md                 终稿语言调整
    ├── weighted.md              分章加权偏好
    ├── ge-style.md              教师改稿案例
    ├── english-patterns.md      英文句型与表达选择
    ├── cover-letter.md          投稿信、返修与回复
    └── journal.md               期刊格式核验
```

**维护提示。** 改增强权限时检查对应章节和 [enhancement.md](ge-lab-writing/references/enhancement.md)。改终稿措辞时优先查 [style.md](ge-lab-writing/references/style.md)。新增模块时同步检查入口链接，运行 `python -X utf8 contributors/BadGuy-hang/export_guide.py` 重新生成单文件指南。当前导出脚本只收集 `references/` 直属 Markdown 文件，改为子目录时也要更新导出与打包逻辑。

<a id="v112-budget"></a>

### 5. 上下文预算与复算

**预算用于回归检查。** 入口目标低于 1,200 Tokens，已定义的单任务测试路径上限为 5,000 Tokens。运行时靠选择性读取控制开销，未实现自动截断、淘汰或强制限额。校对、只交初版、专项任务可以远低于上限。

v1.1.1 常规论文路径读取 `SKILL + workflow + ge-style + english-patterns + weighted`，合计 7,398 Tokens。v1.1.2 的入口从 1,534 降至 894 Tokens。下表文件名省略扩展名，所有行均已计入入口。

| 路径 | 额外文件 | Tokens |
|---|---|---:|
| 仅校对 | 无 | 894 |
| 仅适配期刊 | journal | 1,263 |
| 投稿信 | cover-letter | 1,615 |
| 结果段只交初版，无增强 | workflow、results | 1,492 |
| 实验方法 | workflow、methods、style | 1,809 |
| 图注 | workflow、caption、style | 1,774 |
| 摘要含增强 | workflow、abstract、enhancement、style | 2,108 |
| 讨论含增强 | workflow、results、enhancement、style | 2,100 |
| 结论含增强 | workflow、conclusion、enhancement、style | 2,078 |
| 复杂讨论加查句型及权重 | 上述讨论路径加 english-patterns、weighted | 4,927 |

本表采用 `tiktoken` 的 `o200k_base`，统一 LF 换行，每个文件按完整正文计一次。下列示例可在安装了 tiktoken 的仓库根目录复算代表路径。

```python
from pathlib import Path
import tiktoken

root = Path("ge-lab-writing")
enc = tiktoken.get_encoding("o200k_base")
files = [root / "SKILL.md", *(root / "references").glob("*.md")]
cost = {p.stem: len(enc.encode(p.read_text(encoding="utf-8-sig"))) for p in files}

def tokens(*modules):
    return sum(cost[name] for name in {"SKILL", *modules})

assert tokens() < 1200
print("Methods", tokens("workflow", "methods", "style"))
discussion = ("workflow", "results", "enhancement", "style")
print("Discussion", tokens(*discussion))
assert tokens(*discussion, "english-patterns", "weighted") <= 5000
```

对比旧版常规论文路径，方法段规则文本减少约 75.5%，含增强的讨论段减少约 71.6%。这些是文件计数，不含对话、输入稿、输出或工具开销。整份上传单文件指南仍占全文长度。同一会话切换多个章节时，先前读取的内容可能继续留在上下文中。

<a id="v112-tests"></a>

### 6. 回归结果与已知限制

- [第 1 轮强化语料](training/calibration/round-01/)有 7 段，含 2 段摘要、4 段方法、1 段结论。65 个修订标记归为 16 组修改，只有摘要与结论有教师修订。历史英文稿早于 v1.1.1 校准。
- 两版规则的初版与终稿复写均通过每套 58 项文本检查，另核对数字和引文。14 项历史检查点和 7 个新增边界示例的本次作答通过断言。修正“趋近于零”的检查后，脚本检出了 7 处定向改错。
- 重点复核条件错配。例如 70 °C、18 min 内对应完全浸出，最佳回收率 93.3% 的条件未指定。不能把另一独立段落中的 80 °C、20 h 借给这项结果。
- 同一会话复写且事先已知检查点，4 段方法稿复用了相同表达。文本检查不能证明新样本翻译准确率提高。仓库中的 `training/calibration/round-01/check.py` 只核验归档资料的结构与对应关系。回归复写及定向改错在本地完成，详见[版本报告](GEMScript-Report-v1.1.2.md)。

<a id="v112-rag"></a>

### 7. 与 v1.2.0 检索增强生成（RAG）的衔接

v1.1.2 回答“本次任务需要哪些规则”。v1.2.0 计划进一步回答“在这些规则允许的范围内，哪些历史示例值得参考”。下表右栏为设计方向，尚未实现。

| 边界 | v1.1.2 已实现 | v1.2.0 拟验证 |
|---|---|---|
| 选择依据 | 任务、章节、阶段决定文件路径 | 用相同字段限定检索范围，再按语义相关性筛选片段 |
| 语言参考 | 按需读固定的案例、句型和加权偏好 | 分开索引论文与改稿记录，保留来源、章节、年份、期刊和教师修订身份 |
| 事实隔离 | 原始稿件提供本研究事实，终稿冻结主张 | 检索片段只可提供相应阶段允许的参考，禁止迁入他文的参数、机理或结论 |
| 开销控制 | 预先测量模块路径 | 为返回片段另设数量和 Token 预算。相关性不足或检索不可用时沿用本地规则 |
| 验收 | 规则文件计量与保存文本核验 | 比较检索开关前后的来源可追溯性、跨稿污染、实际开销和人工改稿量 |

<a id="v112-scope"></a>

### 8. 最终升级范围与迁移

- **本次交付**包括统一初版流程、科研事实核验、按章节授权增强、终稿冻结、按需加载与上下文预算检查。保留中文整理稿、初版英文和 Ge 风格终稿的默认顺序，允许两版英文相同。
- **保持不变**的部分包括原训练语料、加权统计与其他三个协作技能。本版未启用向量数据库、自动检索或参数微调，也未将外部双语语料接入写作流程。
- **升级方法**为完整替换 `ge-lab-writing/` 目录，不能只更新 `SKILL.md`。对话平台用新版 Markdown 指南替换旧指南。两种安装方式选一种即可。建议分别试用“只改语法”“仅翻译方法段”“有对照证据的讨论段”，确认前两项不会触发内容增强。

#### Developer summary

Version 1.1.2 routes by task, section and editing stage. Evidence-backed additions belong in the first draft. The final pass preserves scientific claims, conditions and uncertainty. Replace the entire skill directory or the portable guide. The 1,200-token entry threshold and 5,000-token test-path ceiling are regression checks, not runtime truncation. The portable guide still contains every module. Retrieval and model fine-tuning are outside this release. The proposed RAG design retains the same evidence boundaries and falls back to local rules when retrieval is unavailable.

## 1.1.1 · 2026-12-17

- 强化 ge-lab-writing 对独立段落、试剂角色、数值条件和机制证据的检查，区分忠实翻译、定向精简和接受修订。
- 发布[首轮清洗语料](training/calibration/round-01/)、65 条修订分析和 14 个回归样例。保留原 39 篇论文与 189 组改稿统计。未附本轮 Word 原件。
- 更新双语首页与跨平台指南。原始历史资料仍见 v1.1.0。
- Updated writing rules, portable guide and bilingual documentation. Added seven cleaned passages and reproducible edit checks without changing baseline corpus counts.

## 1.1.0

- 公开清洗后的正文、SI 节选和修订对照，新增独立复核脚本，提供可浏览的分析脚本、章界、权重和词组统计。
- 增加写作和训练流程图、多平台安装与验证、完整包校验说明。
- 自有代码采用 MIT，自有文档采用 CC BY 4.0。第三方授权独立保留。
- 延续 1.0.0 的写作规则，本次未加入新的论文或重新拟合模型。

## 1.0.0

- 首次整理可独立使用的能源材料论文写作 Skill 与跨平台指南。
- 支持中文、初版英文、最终英文稿三版对照。
- 引入分章加权偏好、人工改稿规则、投稿信指南和期刊要求核查。

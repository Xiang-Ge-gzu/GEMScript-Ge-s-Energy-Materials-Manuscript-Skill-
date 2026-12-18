---
name: 逻辑自查
description: >-
  对英文科研论文（尤其是电化学储能与材料科学论文的 Results and Discussion 及全稿）执行魔鬼审稿人级的逐段逻辑自查、结构自立分析、图文法医核对、审稿雷区预判及去 AI 套话润色。当用户要求对论文某章节或段落进行严格逻辑审查、结构审校、挑刺纠错或中英对照逐段推敲时激活本技能。
---

# 科研论文逻辑自查与结构审校技能（逻辑自查）

本技能固化了一套面向 *Energy Storage Materials*、*Journal of Energy Chemistry*、*ACS Energy Letters*、*Journal of Energy Storage* 等能源材料期刊的**六维度魔鬼审校工作流**。核心原则是：**不讨好草稿、不放过硬伤、不编造未测机制、不写空洞套话，确保每一段既逻辑自立又严丝合缝地服务全文主线。**

---

## 一、执行流程（每次逐段自查严格按 4 步走）

1. **先读图与源数据，再读文字**：审查任何结果段落前，必须先核对对应主图、SI 附图、Origin 拟合表及前文（如 Introduction / Experimental）的既有表述，绝不凭记忆放行数字或图面细节。
2. **按“六大审校维度”逐句排雷**：逐句扫描原文，将真实发现的漏洞按严重程度分级列出（`【硬伤/错配】` → `【逻辑断层/结构失衡】` → `【审稿必问雷区】` → `【去空话与语感优化】`）。
3. **给出修订版英文 + 逐句精准中文对照**：修改后必须同时展示修订英文与对应中文翻译，方便作者快速核对科学含义与行文逻辑。
4. **确认后再落盘**：逐段推敲阶段先在对话中与作者对齐定稿，避免反复覆盖原文件；整节定稿后再统一同步写入 `.docx`，并严格执行文末「`.docx` 安全回写与 OOXML 校验铁律」。

---

## 二、六大核心审校维度

### 维度 1｜物理化学与热力学底层严谨度（零硬伤）
- **排查概念边界错误**：例如区分两电极热力学全分解电压窗口（如水 `~1.23 V`）与单侧氧化电位；区分“未与阳离子配位的水（uncoordinated water）”与“高活性自由水（free water）”；避免把高分子化学交联词（`cross-linking`）误用于液体氢键网络；区分热力学活度抑制与动力学能垒（`barrier`）。
- **排查对称/热力学反噬**：凡涉及电解液本体性质变化（如溶剂化能增强、黏度升高），必须检查它对**正负极双方**的双向热力学影响，严禁无依据断言某本体效应“只作用于单极而另一极完全不受影响”。
- **严禁超证据断言（Overclaiming）**：
  - 未测流变曲线，不得写 `tailored ink rheology`；
  - 未做 XPS/TEM 界面膜表征，不得用暗示生成 CEI/SEI 的 `passivates`；
  - 未做固相扩散/原位表征，不得断言某电极自放电“由固相过程主导”；
  - 未做 MD 迁移路径分解，优先用 `ion transport` 而非 `ion hopping`；
  - 仅凭肉眼清澈外观，用 `greatly mitigates` 而非绝对化的 `rules out`。
- **正面拆解反直觉数据**：若对照组某单一指标在数值上反而“更强/更优”（如高黏度对照组瞬态 LSV 电流偏低、破坏型添加剂溶剂化能更负），**绝不回避**，必须用 1–2 句正面阐明背后的物理权衡与主导矛盾。

### 维度 2｜结构自立与段落逻辑闭环（紧致、主次分明）
- **段落自立性检查**：
  - 每段只服务**一个清晰子论点**；
  - 句与句之间不得出现逻辑断层（例如从“电解液本体氢键重构”直接跳到“正极靶向抑制”，中间必须有清晰的界面因果过渡句）；
  - 同一段内不能既塞入未验证推测又塞入无关实验操作流水账。
- **主次篇幅配比（一图一节）**：
  - **开篇首节（3.1 ↔ Fig. 1）**：若 Fig. 1 为原理/概念图，严格采用**“破（现有瓶颈）→ 立（核心设计）→ 释（机理图像与理论预言）→ 承（对照矩阵与极简平台交代）”**，常规 XRD/SEM/制备表征压至 2–3 句不喧宾夺主；
  - **SI 辅助数据严禁喧宾夺主**：基础 CV/GCD/长循环与模型拟合（如 Conway 拟合）作为前提或补充佐证时应精炼压缩（4–5 句或并入主数据段），把主要篇幅与逻辑张力集中于主图核心机制；
  - **前后闭环但不重复**：前段已交代的通用过渡，后段直接深化机理，不重复复述同一句话；开篇提出的理论预言，在末节实证数据时必须明确呼应闭环。

### 维度 3｜图文法医级一致与跨章节闭环
- **图文逐项核对**：逐一核查曲线颜色、图例归属（防列序与图例对调）、原子键长归属、坐标轴物理量与单位（如两电极 LSV 横轴应为 `Voltage (V)` 而非 `Potential vs. Ag/AgCl`；漏电流标注单位 `μA` vs `mA`）、以及正文中引用的 $R^2$ 与图面打印值是否口径完全一致。
- **子图引用顺序**：检查各图子图首次引用尽量按 `(a) → (b) → (c)...` 递增，避免无故跳过 `(a)`。
- **方法—结果严格闭环**：核查 Experimental / SI 中提到的每一种表征或计算（如 EIS、ESP、偶极矩等）是否在 Results 或 SI 中真实展示了数据；凡无对应结果的“幽灵方法”必须清除。
- **跨章节术语与数字一致**：确保 Abstract、Introduction、Results、图注、Table 与 SI 中的核心原理口径、电极命名、循环圈数、保持率、时间节点完全统一。

### 维度 4｜审稿人高频质疑预判与提前封堵
- **学科规范称谓**：超级电容器中物理指代优先统一为 `positive electrode` 与 `negative electrode`（仅在需要说明自放电充放电角色时注明 `acting as the cathode during self-discharge`），避免随意混用 `anode/cathode`。
- **零生造词与准确缩写**：除非有充分理论定义必要，避免生造非行业通用概念词（如用行业通用的 `moderate co-solvation` / `without disrupting the base solvation structure` 替代生造复合词）；括号缩写必须紧贴所指对象（如 `additive B (AddB, forming Base-AddB)` 而非 `additive B (Base-AddB)`）。
- **数学符号方向严谨**：负值排序时用 `binding strength (|E_b|)` 或明确 `more negative`，避免写出 `−3.4 > −2.2` 的数学歧义。
- **常见审稿追问一句话前置封堵**：
  - 实际测试电压低于 CV 极限 → 简明交代保守限制以防长时间静置过氧化；
  - 预插层/预钠化步骤 → 一句点明防止初始荷电态（SoC）失配；
  - 聚焦自放电文章的循环测试 → 定位为稳定运行前提（`stable electrochemical basis`）；
  - 微电流离散阶跃 → 一句说明源于测试仪微电流分辨率下限（反映极低漏电流）；
  - 与前作/文献结论存在视角差异 → 以客观拓展视角包容对话（区分单一体系与跨体系调控规律），化冲突为创新高度。

### 维度 5｜去“AI 味”与真实科研论文语感
- **清除预告式空话与自我夸赞**：严禁出现 `Crucially, this resolves an apparent paradox...`、`Remarkably, this groundbreaking observation...`、`This compelling evidence unambiguously...` 等戏剧化空话，**直接用平实陈述句写出数据和因果**。
- **禁用重复副词拐杖**：大幅减少 `Crucially,`、`Specifically,`、`Notably,`、`Remarkably,`、`Interestingly,`、`Fundamentally,`、`Consistently,`、`Noteworthy,` 的堆砌；优先采用主语直接领起的科研句式（如 `In the modified electrolyte, ...`、`As shown in Fig. ..., ...`、`This increase is attributed to ...`、`By contrast, ...`、`Meanwhile, ...`、`These results show that ...`）。
- **严禁段首句式单调重复**：**相邻两段绝不允许同时以 `To + 动词`（“为了……”）开头**；每个二级小节内最多使用 1 次 `To...` 段首，其余段落必须交替使用**表征/方法直入**（`Raman spectroscopy was employed...`）、**工况切入**（`Under a 24 h potentiostatic hold at 2.0 V, ...`）、**结果/主语直入**（`Device-level self-discharge was evaluated...`）或将目的不定式后置。
- **句长与时态纪律**：平均句长控制在 **20–26 词**，长短交替、避免多层嵌套括号或 `where` 从句堆砌；理论预期用 `would / could / is expected to`，具体实验操作与测得结果用过去时，图表展示与普适规律用一般现在时，禁用口语缩写。

### 维度 6｜输出与交付格式规范
每次执行逐段/逐节逻辑自查时，输出结构固定为：
1. **【逐维度逻辑自查清单】**：按严重度列出本节/本段查出的真实问题（无问题则如实说明通过，绝不硬凑）；
2. **【修订版英文 + 精准中文对照】**：每一段英文紧跟准确对应的中文翻译；
3. **【待作者确认/图面联动项】**：明确列出需要作者确认的科学取舍或原图同步微调项。

---

## 三、`.docx` 安全回写与 OOXML 校验铁律（防 Word 报“无法读取的内容”）

当使用 Python 脚本将修订正文写回 Word（`.docx`）文件时，**必须遵守以下 4 条底层工程规范**，彻底杜绝 Microsoft Word 弹出“发现无法读取的内容”告警：

1. **禁止裸 `xml.etree.ElementTree.tostring()` 直接覆盖 `word/document.xml`**：
   - 标准库 `ElementTree` 序列化时会丢弃原 `<w:document>` 根节点上未直接出现的命名空间声明（如 `xmlns:w15`、`xmlns:wp14`），导致与根节点属性 `mc:Ignorable="w14 w15 wp14"` 冲突，并把嵌入式图片的 `a:` / `pic:` 前缀改写为 `ns0:` / `ns4:`，直接触发 Word 严格校验报错。
2. **优先使用 `python-docx` / `lxml`；若必须用 `zipfile` + `ElementTree` 操作 XML**：
   - **完整保留原始 `<w:document ...>` 根节点声明**：写回前用原文档完整的 `<w:document xmlns:... mc:Ignorable="...">` 替换 `ElementTree` 生成的精简根节点，并确保声明包含 `xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"` 与 `xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"`；
   - **还原全部 `ns\d+:` 前缀**：将序列化正文中的 `ns\d+:` 映射还原为标准前缀（如 `a:`、`pic:`），确认正文中零 `ns\d+:` 残留。
3. **落盘前强制执行 4 项自动化校验**：
   - `zipfile.ZipFile.testzip() is None` 且压缩包内全部 `.xml` / `.rels` 可正常解析；
   - `mc:Ignorable` 列出的每个前缀均已在 `<w:document>` 声明，全文件**零未声明前缀**；
   - 每个 `<w:p>` 最多 1 个 `<w:pPr>`、每个 `<w:r>` 最多 1 个 `<w:rPr>` 且位于首位；
   - 核对全部嵌入式图片（`word/media/*`）的 MD5 哈希与 `rId` 关系 100% 完好无损。
4. **先备份再覆盖**：覆盖目标 `.docx` 前始终先在备份目录保留原文件副本。

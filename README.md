# GEMScript

**Ge’s Energy Materials Manuscript Skill · 能源材料论文写作与润色**

输入中文口述、英文草稿或中英混合笔记，得到可逐段核对的**中文整理稿、初版英文、最终英文稿**。适用于能源材料和电化学论文、图注、SI、投稿信及返修信。

[版本下载](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/tag/v1.1.0) · [写作流程](#writing) · [训练流程](#training) · [更新记录](CHANGELOG.md) · [版本维护](MAINTAINING.md)

## 先选下载内容

| 目的 | 下载 | 操作 |
|---|---|---|
| 直接在聊天窗口写作 | [单文件指南](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.0/GEMScript-Guide-v1.1.0.md) | 上传到新会话，粘贴下方指令 |
| 在 Codex 或 Claude Code 使用 | [写作 Skill](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.0/GEMScript-Skill-v1.1.0.zip) | 解压并复制整个 ge-lab-writing 目录 |
| 复核论文和改稿样本，继续校准 | [清洗后的训练资料](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.0/GEMScript-Training-v1.1.0.zip) | 解压到独立目录，先读本文训练部分 |

清洗包包含 training 目录、文档及写作规则。**日常写作只需前两项中的一项。**

## 第一次使用

把以下指令保存为项目指令，或连同指南一起发送。之后按需提供稿件类型、目标期刊、字数和原始内容。

> 请先阅读 GEMScript 写作指南，再处理我的材料。保留数值、单位、样品对应关系、否定和推测语气。先起草通用学术英文，再按照 ge老师的写作规则润色。短文按中文整理稿、初版英文、最终英文稿三列输出，长稿用三个完整区块。缺失信息在正文后单列。引用、机制和期刊要求均不得编造。

**用模拟数据试写**

> 请写 Results and Discussion 中的一小段。相同测试条件下，对照组的容量保持率是 82%，改性组是 91%。还没验证具体机制。

| 中文整理稿 | 初版英文 | 最终英文稿 |
|---|---|---|
| 相同条件下，对照组和改性组的容量保持率分别为 82% 和 91%。具体机制尚未验证。 | Under identical test conditions, capacity retention was 82% for the control and 91% for the modified sample. The mechanism has yet to be verified. | Under identical test conditions, the modified sample exhibited a capacity retention of 91%, 9 percentage points higher than that of the control (82%). The underlying mechanism remains to be verified. |

验收时留意两点。差值应为 **9 个百分点**，机制应保持未验证状态。两版英文都需作者复核。只要英文时可追加“仅返回最终英文稿”。

## 按平台安装

### ChatGPT

1. 侧栏新建项目，命名为 GEMScript。在项目中添加单文件指南作为来源。
2. 打开项目设置，将上方指令粘贴到项目指令并保存。
3. 在该项目中新建对话，用模拟数据试写。如果只用一次，直接在普通对话上传指南并发送指令即可。

[ChatGPT 项目说明](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

### Claude 网页版

1. 打开 Projects，创建 GEMScript 项目。
2. 在项目知识库中添加单文件指南，在项目指令中粘贴上方指令。
3. 从项目内发起会话，发送段落与修改目标。换稿时开新对话，避免沿用上一篇的样品编号。

[Claude 项目说明](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects)

### Gemini

1. 在网页版打开 Gems，新建一个 Gem，填写名称并粘贴上方指令。
2. 在 Knowledge 中添加指南，保存后打开该 Gem 试写。
3. 若当前账号没有对应入口，使用下方通用方式。

[Gemini Gems 说明](https://support.google.com/gemini/answer/15146780?hl=en)

### DeepSeek、Kimi、通义千问及其他对话平台

若会话支持附件，上传单文件指南并附上指令。若不支持 Markdown，将指南另存为 UTF-8 的 TXT 文件，或粘贴相关章节。新会话没有项目知识库时需重新提供指南。不要只发送本地路径或假定助手能访问 GitHub。

### Codex 与 Claude Code

解压写作 Skill 包，在论文项目根目录按工具选择以下路径。确保 SKILL.md 与 references 在同一层级，避免重复嵌套。

| 工具 | 项目内入口 | 调用示例 |
|---|---|---|
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/ge-lab-writing/SKILL.md` | `$ge-lab-writing 请润色以下摘要，输出三版。` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/ge-lab-writing/SKILL.md` | `/ge-lab-writing 请把以下口述写成图注。` |

例如，在论文项目根目录运行下面一组 PowerShell 命令。假设压缩包已解压至下载目录下的 GEMScript-Skill-v1.1.0。首次安装选一种工具执行，升级前备份已有修改。

```powershell
$src = "$HOME/Downloads/GEMScript-Skill-v1.1.0/ge-lab-writing"
$dest = ".agents/skills"  # Claude Code 改成 ".claude/skills"
New-Item -ItemType Directory -Force -Path $dest | Out-Null
if (Test-Path "$dest/ge-lab-writing") { throw "技能已存在，请先备份旧版" }
Copy-Item -LiteralPath $src -Destination $dest -Recurse
Test-Path "$dest/ge-lab-writing/SKILL.md"
```

返回 True 后重新打开项目会话。若技能未出现，核对路径、文件名和项目权限。使用新版单文件指南时，替换旧附件，避免两套指令冲突。

<a id="writing"></a>

## 写作流程

```mermaid
flowchart TD
 A[中文口述、英文草稿或中英混合材料] --> B[识别体裁、章节、目标刊及稿型]
 B --> C[整理中文，核对对象、条件、数值与限定]
 C --> D[通用学术写作与证据审校，保存初版英文]
 D --> E[按 ge老师亲改记录和分章加权偏好润色]
 E --> F[核对事实和期刊要求，生成最终英文稿]
 F --> G[三版对照，单列待确认项]
 G --> H[作者审阅，保留人工修订及版本来源]
```

初版英文保留通用学术写作结果，最终英文按明确的人工改稿意图和同章节偏好调整。表达已经合适时两版可以一致。指定期刊时请同时提供稿型与投稿阶段。助手无法访问期刊官网时，请提供最新作者指南，未核实项目保留为待核。

<a id="training"></a>

## 训练流程

下图描述维护者的完整本地流程。公开包从清洗后的语料开始，读者可以直接复算加权统计。

```mermaid
flowchart TD
 A[把新文件放入未参与训练] --> B[清单监听登记，用户发送更新语料]
 B --> C[核对文件哈希、题名、DOI 和版本]
 C --> D[正文分章清洗，SI 独立归档]
 C --> E[区分老师与学生修订，提取独立或内嵌投稿信]
 D --> F[按体裁、章节、年份和 JIF 重算覆盖率]
 E --> G[核对改前、改后、来源及适用语境]
 F --> H[对照旧规则，仅采纳有证据的变化]
 G --> H
 H --> I{语料、技能与原件核验通过？}
 I -->|否| J[保留在待处理区，列明疑点]
 I -->|是| K[更新已纳入清单，归档原件并导出新版指南]
```
训练指通过语料和改稿记录校准写作规则，不改变模型权重。普通对话可以协助比较两个版本。要写回项目文件，请使用有本地文件访问和 Python 执行能力的环境。

### 下载与复核

| 公开内容 | 用法 |
|---|---|
| [39 篇分章 Markdown 和 11 份 SI 节选](training/data/) | 按编号查看标题、年份、原始 DOI 和正文。正文共 228 个章节，SI 单独归档 |
| [189 组独立修订分析](training/data/revisions.md) | 184 组提供改前改后对照，5 组涉及称呼或作者信息，仅保留意图 |
| [8 组投稿信片段](training/data/letters.md) | 与论文修订样本有重合，不能相加计数。部分称呼已替换 |
| [分析脚本与方法](training/) | 查看段落处理、词组统计、加权方法与数据边界 |
| [逐篇权重](training/论文权重.csv) · [覆盖率](training/加权词组.csv) | 对比原始分布与加权结果 |

公开版提供整理后的文本及脚本。PDF、Word 原件、图片视频、完整投稿信、联系方式、原始缓存及本机依赖不随清洗包分发。文献解析可能造成公式、化学式、单位或分栏错误，引用时请核对 DOI 对应的原文。

下载并解压清洗包，进入包含 training 的目录。使用 Python 3.11 或更高版本，在终端运行以下命令。无需 API 密钥或第三方库。

```shell
python -X utf8 training/check_public.py
```

脚本从公开 Markdown 重新计算分章词组覆盖率，核对 836 行统计及命中论文编号。看到 Verified 表示与本版统计一致。它不会联网，也不会更改文件。

如需检查下载完整性，可下载 [SHA256SUMS.txt](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.0/SHA256SUMS.txt)。Windows 示例：

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath .\GEMScript-Training-v1.1.0.zip
```

### 继续校准

1. **只有清洗包时**，在本地建立工作副本。按分篇 Markdown 的格式保存新正文，将新修订按“原文、改后、修改理由、修订者”对齐。比较相同体裁及章节，先形成待审建议。不要直接改动发布基准或把新稿提交到公开 Issue。
2. **维护原始资料时**，新增文件放入本地“未参与训练”。检查标题、DOI、哈希、Word 修订者和内嵌投稿信。按章节清洗，复核首尾句和数据。原始资料处理脚本依赖本地档案，不能只用公开清洗包完成 PDF 解析和原件核验。
3. 人工审阅新增证据后更新规则、统计和版本测试。对外分发前复核授权，移除联系方式和未授权信息。在仓库根目录运行 `python -X utf8 export_guide.py` 生成新版单文件指南。

可直接发送给助手的指令：

> 请按 GEMScript 的同体裁、同章节样本，对比下方原稿和人工修订。列出修改前、修改后、修改目的、证据和适用边界。区分个别编辑与可复用规则，标明待核项，不要把 AI 输出归给老师。



### 怎样理解权重

- 论文去重后按体裁和章节分别统计。一篇论文的同一表达出现多次，只计一次。分母只包含有对应章节的有效论文。
- 2018 年及以前的 11 篇保留作历史对照。当前 27 篇研究论文和 1 篇综述参与加权。综述样本少，避免推广到其他体裁。
- 使用同一年度 JIF，以库内期刊降序排名，时间半衰期为 3 年。权重为 `2^((发表年−最新年)/3) × (2−(排名−1)/(期刊数−1))`。缺指标者待核。期刊权重只是本项目的选择，不能证明单篇论文写作质量。
- 区分学生修改、老师亲改和共同修改。两版 AI 英文都不能充当老师亲改证据。优先核对事实、期刊硬性要求和明确的人工修改意图。

## 许可与来源

- 项目自有代码采用 [MIT](LICENSE)。项目自有说明文档、流程图和写作指南采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。复用文档时请注明 GEMScript contributors、项目链接、许可和改动。
- 论文、SI、原始稿件与批注、图表、数据库、第三方程序及依赖遵循各自权利和授权条件。公开下载不改变这些材料的许可。具体范围见 [许可说明](NOTICE.md)。
- 方法参考 [Nature Skills](https://github.com/Yuan1z0825/nature-skills)、[Scientific Agent Skills](https://github.com/K-Dense-AI/scientific-agent-skills)。期刊数据来自 [ShowJCR](https://github.com/hitfyd/ShowJCR)。本项目独立维护，不代表上述项目、期刊或平台背书。

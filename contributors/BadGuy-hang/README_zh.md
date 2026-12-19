# BadGuy-hang 工作区 · `ge-lab-writing` 写作技能与语料训练体系

[English](README.md) · **简体中文** · [返回开发版首页](../../README_zh.md) · [v1.x 详版日志](CHANGELOG_v1.md)

> 本目录归档并维护 [@BadGuy-hang](https://github.com/BadGuy-hang) 开发的 **`ge-lab-writing`（v1.1.2）按需加载写作技能**、**跨平台单文件写作指南**，以及 **39 篇课题组论文 / 189 组改稿的语料校准与复核体系**。

[技能入口](ge-lab-writing/SKILL.md) · [跨平台写作指南](跨平台写作指南.md) · [训练资料](training/) · [项目导航](项目导航.md) · [训练流程指引](训练流程指引.md) · [v1.1.2 回归报告](GEMScript-Report-v1.1.2.md)

---

## v1.1.2 · 按需加载与科学翻译

[新版安装包](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.2/GEMScript-Skill-v1.1.2.zip) · [跨平台写作指南](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.2/GEMScript-Guide-v1.1.2.md) · [更新与回归报告](GEMScript-Report-v1.1.2.md) · [校验值](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.2/SHA256SUMS.txt)

当前源码使用[统一初版流程](ge-lab-writing/references/workflow.md)，按任务读取对应章节，仅在有依据时进行[学术增强](ge-lab-writing/references/enhancement.md)；初版确定后，[课题组润色](ge-lab-writing/references/style.md)冻结科学主张、只调整表达；只校对语法时直接修正，不扩写。本地安装请复制完整的 `ge-lab-writing/` 目录（保留 `references/`）。

<a id="start"></a>

## 快速开始

**对话平台** — 上传 [跨平台写作指南.md](跨平台写作指南.md)（或从 Release 下载 `GEMScript-Guide-v1.1.2.md`）至 ChatGPT 项目、Claude 项目、Gemini Gem、DeepSeek 或 Kimi，并将下方指令保存为项目说明：

> 请按 GEMScript 整理我接下来提供的材料。先核对样品、测试条件、数据与不确定性，再输出中文、初版英文和最终英文稿。缺失信息单列待核。

**本地 AI 助手** — 复制 `contributors/BadGuy-hang/ge-lab-writing/` 整个目录至项目的技能目录：

| 工具 | 文件入口 | 调用方式 |
| :--- | :--- | :--- |
| Codex / Antigravity | `.agents/skills/ge-lab-writing/SKILL.md` | `$ge-lab-writing` |
| Claude Code | `.claude/skills/ge-lab-writing/SKILL.md` | `/ge-lab-writing` |

**试写一段**（模拟数据）：

> 按 GEMScript 写结果段，给出三版对照。同一条件下，对照组容量保持率为 82%，改性组为 91%。原因还没有验证。

| 中文整理稿 | 初版英文 | 最终英文稿 |
| :--- | :--- | :--- |
| 相同条件下，对照组和改性组的容量保持率分别为 82% 和 91%。机理尚未验证。 | Under identical conditions, capacity retention was 82% for the control and 91% for the modified sample, a difference of 9 percentage points. The mechanism remains unverified. | Under identical conditions, the modified sample retained 91% of its capacity, 9 percentage points more than the control (82%). The mechanism remains unverified. |

---

## 两阶段框架与模块索引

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

| 你的任务 | 使用的规则文件 |
| :--- | :--- |
| 统一入口 | [SKILL.md](ge-lab-writing/SKILL.md) |
| 写摘要或引言 | [abstract.md](ge-lab-writing/references/abstract.md) · [introduction.md](ge-lab-writing/references/introduction.md) |
| 整理实验方法 | [methods.md](ge-lab-writing/references/methods.md) |
| 写结果、讨论或结论 | [results.md](ge-lab-writing/references/results.md) · [conclusion.md](ge-lab-writing/references/conclusion.md) |
| 写图注或 SI | [caption.md](ge-lab-writing/references/caption.md) |
| 写投稿/返修信或核对期刊格式 | [cover-letter.md](ge-lab-writing/references/cover-letter.md) · [journal.md](ge-lab-writing/references/journal.md) |
| 按需参考表达案例与偏好 | [ge-style.md](ge-lab-writing/references/ge-style.md) · [english-patterns.md](ge-lab-writing/references/english-patterns.md) · [weighted.md](ge-lab-writing/references/weighted.md) |

---

<a id="training"></a>

## 训练资料、校准与复核命令

- **公开语料基线**：[39 篇论文与 11 份 SI 节选](training/data/) · [189 组修订对照](training/data/revisions.md) · [8 组投稿信节选](training/data/letters.md) · [论文权重](training/论文权重.csv) · [加权词组](training/加权词组.csv)
- **首轮强化校准（Round 01）**：[七组对照](training/calibration/round-01/强化训练语料.md) · [65 条修订分析](training/calibration/round-01/逐条分析.md) · [分析报告](training/calibration/round-01/分析报告.md) · [校准说明](training/calibration/round-01/README.md)
- **导航与归档**：[项目导航](项目导航.md) · [训练流程指引](训练流程指引.md) · [v1.0.0–v1.1.2 详版日志归档](CHANGELOG_v1.md)

在仓库根目录执行复核与单文件指南重新导出（Python 3.11+）：

```shell
python -X utf8 contributors/BadGuy-hang/training/check_public.py
python -X utf8 contributors/BadGuy-hang/training/calibration/round-01/check.py
python -X utf8 contributors/BadGuy-hang/export_guide.py
```

---

授权说明见根目录 [LICENSE](../../LICENSE) 与 [NOTICE.md](../../NOTICE.md)，项目维护规范见 [MAINTAINING.md](../../MAINTAINING.md)。

# BadGuy-hang Workspace · `ge-lab-writing` & Training Corpus

**English** · [简体中文](README_zh.md) · [Back to Dev Hub](../../README_en.md) · [v1.x Detailed Changelog](CHANGELOG_v1.md)

> This workspace preserves the **v1.1.2 `ge-lab-writing`** modular scientific writing skill, single-file portable guide, and the **39-paper / 189-revision curated corpus** maintained by [@BadGuy-hang](https://github.com/BadGuy-hang).

[Start writing](ge-lab-writing/SKILL.md) · [Single-file guide](跨平台写作指南.md) · [Explore training data](training/) · [Project map (ZH)](项目导航.md) · [v1.1.2 report](GEMScript-Report-v1.1.2.md)

---

## v1.1.2 · On-Demand Loading and Scientific Translation

[Skill ZIP](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.2/GEMScript-Skill-v1.1.2.zip) · [Portable guide](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.2/GEMScript-Guide-v1.1.2.md) · [Release and regression report](GEMScript-Report-v1.1.2.md) · [Checksums](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.2/SHA256SUMS.txt)

The [draft workflow](ge-lab-writing/references/workflow.md) selects only the relevant section. Evidence-based [interpretation and significance](ge-lab-writing/references/enhancement.md) belong strictly in the first draft. [Lab-style editing](ge-lab-writing/references/style.md) freezes scientific claims and adjusts language only. Grammar-only requests skip expansion. Copy the complete `ge-lab-writing/` folder when installing locally.

<a id="start"></a>

## Quick Start

**Chat platforms** — Attach [跨平台写作指南.md](跨平台写作指南.md) (or download `GEMScript-Guide-v1.1.2.md` from Releases) to a ChatGPT project, Claude project, Gemini Gem, DeepSeek, or Kimi conversation, and save the prompt below as project instructions:

> Follow GEMScript for the material I provide next. Check samples, test conditions, values and uncertainty. Return the Chinese rendering, first English draft and final English version. List unresolved questions separately.

**Local AI agents** — Copy `contributors/BadGuy-hang/ge-lab-writing/` (including `references/`) into your project or global skills directory:

| Agent | Entry Point | Invoke |
| :--- | :--- | :--- |
| Codex / Antigravity | `.agents/skills/ge-lab-writing/SKILL.md` | `$ge-lab-writing` |
| Claude Code | `.claude/skills/ge-lab-writing/SKILL.md` | `/ge-lab-writing` |

**Try a paragraph** (illustrative data):

> Use GEMScript to write a Results paragraph in three aligned versions. Under identical conditions, capacity retention was 82% for the control and 91% for the modified sample. The mechanism is unverified.

| Chinese rendering | First English draft | Final English version |
| :--- | :--- | :--- |
| 相同条件下，对照组和改性组的容量保持率分别为 82% 和 91%。机理尚未验证。 | Under identical conditions, capacity retention was 82% for the control and 91% for the modified sample, a difference of 9 percentage points. The mechanism remains unverified. | Under identical conditions, the modified sample retained 91% of its capacity, 9 percentage points more than the control (82%). The mechanism remains unverified. |

---

## Architecture & Stage Boundaries

```mermaid
flowchart TD
 A["Notes or draft"] --> B{"Identify the task"}
 B -->|Proofread only| C["Make only the requested corrections"]
 B -->|Letter or formatting| D["Use the relevant specialist guide"]
 B -->|Manuscript| E["Stage 1 · Check meaning and conditions"]
 E --> F["Read the relevant section rules"]
 F -->|Supported and allowed| G["Explain significance, mechanism or novelty"]
 F -->|No additions| H["Verify and save the first English draft"]
 G --> H
 H -->|Draft only| I["Return the draft"]
 H -->|Final version needed| J["Freeze claims, conditions and certainty"]
 J --> K["Stage 2 · Edit in Ge lab style"]
 L["Optional phrasing or weighted preferences"] -.-> K
 K --> M{"Check against input and draft"}
 M -->|Wording drift| K
 M -->|Scientific error| E
 M -->|Consistent| N["Default output · Chinese, draft and final English"]
```

| Stage | Allowed edits | Limits |
| :--- | :--- | :--- |
| [First draft](ge-lab-writing/references/enhancement.md) | Use controls, characterization and documented context to explain significance, interpret mechanisms or highlight design advances. | Keep unsupported explanations outside the manuscript. Skip additions in Methods and captions. Note the basis for new interpretations separately. |
| [Ge lab style](ge-lab-writing/references/style.md) | Adjust subjects, syntax, word choice and transitions using Ge's editing preferences. | Preserve every scientific claim and its degree of certainty. Correct scientific errors in the first draft before updating the final version. |

### Module Index (`ge-lab-writing/`)

| Task | Relevant rules |
| :--- | :--- |
| Entry router | [SKILL.md](ge-lab-writing/SKILL.md) |
| Abstract or introduction | [abstract.md](ge-lab-writing/references/abstract.md) · [introduction.md](ge-lab-writing/references/introduction.md) |
| Experimental procedures | [methods.md](ge-lab-writing/references/methods.md) |
| Results, discussion or conclusion | [results.md](ge-lab-writing/references/results.md) · [conclusion.md](ge-lab-writing/references/conclusion.md) |
| Captions or SI | [caption.md](ge-lab-writing/references/caption.md) |
| Correspondence or formatting | [cover-letter.md](ge-lab-writing/references/cover-letter.md) · [journal.md](ge-lab-writing/references/journal.md) |
| Optional style references | [ge-style.md](ge-lab-writing/references/ge-style.md) · [english-patterns.md](ge-lab-writing/references/english-patterns.md) · [weighted.md](ge-lab-writing/references/weighted.md) |

---

<a id="training"></a>

## Training Corpus, Calibration & Verification

- **Baseline corpus**: [39 papers & 11 SI excerpts](training/data/) · [189 revision analyses](training/data/revisions.md) · [8 cover-letter excerpts](training/data/letters.md) · [Paper weights](training/论文权重.csv) · [Phrase coverage](training/加权词组.csv)
- **Round-01 calibration**: [7 parallel passages](training/calibration/round-01/强化训练语料.md) · [65 tracked changes](training/calibration/round-01/逐条分析.md) · [Analysis report](training/calibration/round-01/分析报告.md) · [Calibration README](training/calibration/round-01/README.md)
- **Guides**: [Project map](项目导航.md) · [Training workflow guide](训练流程指引.md) · [v1.x Detailed Changelog](CHANGELOG_v1.md)

Run read-only verification and single-file guide export from the repository root (Python 3.11+):

```shell
python -X utf8 contributors/BadGuy-hang/training/check_public.py
python -X utf8 contributors/BadGuy-hang/training/calibration/round-01/check.py
python -X utf8 contributors/BadGuy-hang/export_guide.py
```

---

Project licensing: [MIT](../../LICENSE) for code, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for original documentation. See [NOTICE.md](../../NOTICE.md) and [MAINTAINING.md](../../MAINTAINING.md).

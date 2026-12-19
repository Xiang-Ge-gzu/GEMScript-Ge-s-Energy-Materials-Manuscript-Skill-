# GEMScript · Ge’s Energy & Materials Manuscript Skill

[English](README.md) · [简体中文](README_zh.md)

**From experimental figures to an English manuscript.** GEMScript supports energy storage and materials research. Start with ge-lab-writing for a side-by-side revision of your notes. If you have raw data and figures, prepare the plots and outline first, then draft and audit the manuscript.

[Start writing](ge-lab-writing/SKILL.md) · [Explore training data](training/) · [Single-file guide](跨平台写作指南.md) · [v1.1.2 downloads](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/tag/v1.1.2)

[Quick start](#start) · [Architecture](#architecture) · [Skill index](#skills) · [Calibration](#training) · [Contributors](#credits) · [Literature](#papers)
## 📁 *开发版* 协作与提交说明

为了保证主分支 `main` 随时是可运行的稳定版本，大家统一按下面流程协作：

1. **🌿 各用各的分支（严禁直推 `main`）**  
   主分支已开启保护规则，直接推送会被拦截。每人固定在自己的分支上开发（例如 `dev-姓名拼音`），用 AI 或 Trae 写完代码后，也一样只提交到自己的分支。

2. **🔄 开工前先同步**  
   每次开始新功能前，先把 `main` 的最新代码拉取/合并回自己的分支，避免基于旧版本改出大面积冲突。

3. **📬 改完提 Pull Request（PR）**  
   完成一段功能后，在 GitHub 上发起从 `自己的分支 → main` 的 PR，并在标题里写清“改了什么功能”。老师审核通过后再合并。

4. **💥 遇到冲突先看分支名**  
   提示冲突时，先看 `<<<<<<<` 和 `>>>>>>>` 后面跟着的分支名（`Current` 是当前打开的分支，`Incoming` 是准备合并进来的分支）。不确定保留哪一版时，截图发群里一起确认，**确认后记得把冲突标记符号删干净再提交**。

5. **📂 守好各自责任区**  
   每人只修改自己负责的文件夹里的文件；确实需要动别人的目录或根目录公共文件时，先在群里打个招呼。

---
## v1.1.2 · On-demand loading and scientific translation

[Skill ZIP](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.2/GEMScript-Skill-v1.1.2.zip) · [Portable guide](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.2/GEMScript-Guide-v1.1.2.md) · [Release and regression report](GEMScript-Report-v1.1.2.md) · [Checksums](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.2/SHA256SUMS.txt)

The [draft workflow](ge-lab-writing/references/workflow.md) selects the relevant section. Evidence-based [interpretation and significance](ge-lab-writing/references/enhancement.md) belong in the first draft. [Lab-style editing](ge-lab-writing/references/style.md) preserves its claims. Grammar-only requests skip expansion. Copy the complete ge-lab-writing directory for this version. Loading the entire portable guide still uses its full input length. The v1.1.2 downloads below are historical.

## Choose a starting point

**[Project map](项目导航.md)** · [Papers and SI](training/data/) · [Revision pairs](training/data/revisions.md) · [Training guide](训练流程指引.md) · [Portable writing guide](跨平台写作指南.md)

The project map, training guide and portable writing instructions are in Chinese. The steps below cover setup and verification in English.

| What you have | Start with | What you get |
|---|---|---|
| Chinese notes, English text, SI or a cover letter | [ge-lab-writing](#lab-writing) | Chinese rendering, first English draft and lab-style revision |
| Main figures and a research question | [energy-materials-paper-writing](#paper-writing) | Claims by figure, evidence gaps and section outline |
| A draft, figures and supporting information | [逻辑自查](#logic-review) | Prioritized findings, bilingual revisions and author queries |
| Raman or LSV data and an Origin project | [origin-scientific-plotting](#origin-plotting) | Editable plots and fit or threshold checks |

Use any skill on its own. The arrows below show how an author can pass reviewed outputs between skills on one paper.

```mermaid
flowchart LR
 A["Raw data"] --> B["OriginPro plotting"]
 B -->|Figures and SI| C["Manuscript planning"]
 C -->|Outline and evidence| D["ge-lab-writing · Draft by section"]
 E["Lab notes"] --> D
 D -->|Verify and freeze claims| G["Ge lab style"]
 G -->|Three versions| F["Logic audit"]
 B -->|Plots and data| F
 F -->|Author-reviewed changes| D
```

<a id="start"></a>

## Quick start

**First session.** Attach the [portable guide](跨平台写作指南.md) and save the prompt below as project instructions. Jump to [three-version output](跨平台写作指南.md#冻结与交付), [cover letters](跨平台写作指南.md#英文投稿信与返修信), [revision rules](跨平台写作指南.md#ge老师改稿指南) or [journal adaptation](跨平台写作指南.md#期刊适配).

> Follow GEMScript for the material I provide next. Check samples, test conditions, values and uncertainty. Return the Chinese rendering, first English draft and final English version. List unresolved questions separately.

**Chat platforms** — Download the [Markdown guide](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.2/GEMScript-Guide-v1.1.2.md) and add it to a ChatGPT project, Claude project or Gemini Gem. You can also attach it to a chat in DeepSeek or Kimi where supported. Paste the text if Markdown uploads are unavailable. Supply it again in new chats without shared project knowledge.

**Local agents** — Extract the [writing skill](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.2/GEMScript-Skill-v1.1.2.zip) and copy the entire ge-lab-writing folder, including references. Paths below are relative to your manuscript project. Get the other three skills separately from the directories in the index.

| Agent | Entry point | Invoke |
|---|---|---|
| Codex | `.agents/skills/ge-lab-writing/SKILL.md` | `$ge-lab-writing` |
| Claude Code | `.claude/skills/ge-lab-writing/SKILL.md` | `/ge-lab-writing` |

**Try a paragraph** (illustrative data)

> Use GEMScript to write a Results paragraph in three aligned versions. Under identical conditions, capacity retention was 82% for the control and 91% for the modified sample. The mechanism is unverified.

| Chinese rendering | First English draft | Final English version |
|---|---|---|
| 相同条件下，对照组和改性组的容量保持率分别为 82% 和 91%。机理尚未验证。 | Under identical conditions, capacity retention was 82% for the control and 91% for the modified sample, a difference of 9 percentage points. The mechanism remains unverified. | Under identical conditions, the modified sample retained 91% of its capacity, 9 percentage points more than the control (82%). The mechanism remains unverified. |

The difference is 9 percentage points. Both drafts preserve uncertainty about the mechanism. Long manuscripts use three complete blocks. For submission checks, supply the journal, article type and submission stage, then verify the current author instructions.

<a id="architecture"></a>

## Architecture and first-draft credits

**ge-lab-writing v1.1.2 separates scientific drafting from lab-style editing.** The draft establishes which claims the evidence supports. The final pass improves how those claims read. A grammar-only request goes straight to the requested corrections.

### How the first draft is built

The [local workflow](ge-lab-writing/references/workflow.md) combines section planning from [nature-writing in nature-skills](https://github.com/Yuan1z0825/nature-skills/tree/main/skills/nature-writing) with evidence checks from [scientific-writing in Scientific Agent Skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/scientific-writing). Both methods inform a single drafting pass. Neither upstream skill needs to be installed or run.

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

### What each stage can change

| Stage | Allowed edits | Limits |
|---|---|---|
| [First draft](ge-lab-writing/references/enhancement.md) | Use controls, characterization and documented context to explain significance, interpret mechanisms or highlight design advances. | Keep unsupported explanations outside the manuscript. Skip additions in Methods and captions. Note the basis for new interpretations separately. |
| [Ge lab style](ge-lab-writing/references/style.md) | Adjust subjects, syntax, word choice and transitions using Ge’s editing preferences. | Preserve every scientific claim and its degree of certainty. Correct scientific errors in the first draft before updating the final version. |

For example, slower self-discharge at higher electrolyte concentration alone cannot establish restricted ion transport. If diffusion measurements under comparable conditions support that interpretation, the draft may propose it and the final version must preserve the uncertainty.

<a id="skills"></a>

## Skill index and usage

Copy the chosen folder from the repository into your project’s skills directory. Adapt the figure numbers and experimental conditions in the prompts below.

<a id="lab-writing"></a>

### 01 · ge-lab-writing | Lab-specific drafting and editing

[Skill entry](ge-lab-writing/SKILL.md) · [Calibration evidence](#training) · [v1.1.2 release and regression report](GEMScript-Report-v1.1.2.md)

**Load rules by task and section.** Supply the source text, section, conditions, controls and uncertainties. The directory version reads only the files required for the current step and skips the training archive. Uploading the portable guide still uses its full input length.

| Task | Relevant rules | Example request |
|---|---|---|
| Abstract or introduction | [Title and abstract](ge-lab-writing/references/abstract.md) or [Introduction](ge-lab-writing/references/introduction.md) | Highlight the design difference supported by these controls. Avoid priority claims. |
| Experimental procedures | [Methods](ge-lab-writing/references/methods.md) | Keep quantities per sample, order of addition and citations. Omit interpretation. |
| Results, discussion or conclusion | [Results and discussion](ge-lab-writing/references/results.md) or [Conclusion](ge-lab-writing/references/conclusion.md) | Separate observations from interpretations and identify evidence for each new inference. |
| Captions or SI | [Captions and SI](ge-lab-writing/references/caption.md) | Describe panels 4a–d in order. Do not infer unmeasured properties. |
| Correspondence or formatting | [Letters](ge-lab-writing/references/cover-letter.md) or [Journal checks](ge-lab-writing/references/journal.md) | Check the journal format only. Leave the text unchanged. |

**Control the output.** Ask for “first English draft only” to skip personalization or “edit my approved draft in Ge lab style only” to start at stage two. The two English versions may be identical. Both are AI drafts and must stay separate from verified edits by Ge.

Optional references · [Revision examples](ge-lab-writing/references/ge-style.md) · [English patterns](ge-lab-writing/references/english-patterns.md) · [Weighted preferences](ge-lab-writing/references/weighted.md)

<a id="paper-writing"></a>

### 02 · energy-materials-paper-writing | Energy materials manuscript writing

[energy-materials-paper-writing/SKILL.md](energy-materials-paper-writing/SKILL.md)

**Have the figures but need a manuscript outline?** Use this skill to plan the paper, reorder sections and prepare for submission. For a single paragraph in the lab’s English style, use [ge-lab-writing](ge-lab-writing/).

1. **Supply** the journal and article type, research question, figures and captions, experimental conditions, controls and key results.
2. **Map the argument.** Connect each figure to a question raised in the introduction. Separate observations, possible explanations and supported conclusions. Record reproducibility details in Methods.
3. **Review the output.** Request an outline, one section or a full English draft. Check terminology, tense, comparison criteria and claims. Current journal instructions take precedence over suggested lengths.

#### A five-section drafting plan

| Section | Starting structure | Author check |
|---|---|---|
| Abstract | Context, gap, strategy, evidence, result and significance in roughly 150–220 words | Does the headline number include test conditions? |
| Introduction | Narrow the question to a measurable trade-off in 3–4 paragraphs | Does the limitation motivate the study? |
| Methods | Materials, preparation, testing and normalization in experimental order | Could another lab repeat the work? |
| Results and Discussion | Model → simulation → synthesis and controls → half-cell diagnostics → device validation → matched comparisons | Use only steps supported by actual data. |
| Conclusion | Revisit the problem, strategy, quantitative result and limits in one paragraph of roughly 120–180 words | Has an unsupported claim slipped in? |

The skill includes 18 writing rules and eight final checks. For an *ACS Energy Letters* submission, prioritize the strongest evidence. In a full *Energy Storage Materials* article, expand on key controls and validation.

> Example: We are targeting Energy Storage Materials. Outline the Results using Figures 1–5. Identify the claim each figure supports and any missing controls. Wait for my review before drafting the abstract.

<a id="logic-review"></a>

### 03 · 逻辑自查 | Scientific logic and figure consistency

[逻辑自查/SKILL.md](逻辑自查/SKILL.md)

**When a paragraph claims to prove a mechanism, what did the figure actually measure?** Supply the Results, figures, captions, relevant methods and SI. Without the figures, the review is limited to the supplied text and data.

The audit covers physical chemistry, paragraph logic, consistency across figures and sections, likely reviewer objections, scientific English and output formatting. Paragraph reviews return three parts.

- **Findings by severity** with the affected passage or a clear indication that the check passed.
- **Bilingual revision** with each revised English paragraph followed by its Chinese translation.
- **Author decisions** covering unresolved data, interpretations and corresponding figure edits.

**Example checks.** If the legend uses μA and the text uses mA, trace the conversion to the instrument export. Identify the reference for electrode potentials and the terminals for device voltages. For negative binding energies, check both the inequality and its physical interpretation.

For Word edits, back up the document, validate XML, image hashes and relationships, then inspect the layout in Word.

> Example: Compare the mass normalization in Figure 3, Table S2 and Section 2.3. Flag comparisons that mix electrode mass and active material mass. Do not infer missing conversion factors.

<a id="origin-plotting"></a>

### 04 · origin-scientific-plotting | Scientific plotting in OriginPro

[origin-scientific-plotting/SKILL.md](origin-scientific-plotting/SKILL.md)

**Build editable figures from raw data.** Execution requires local file access on Windows, OriginPro, Python and pywin32. The skill controls OriginPro through COM and LabTalk. A chat-only session can help plan figures or draft scripts.

| Workflow | Inputs | Output and checks |
|---|---|---|
| Raman spectra | Wavenumber, intensity, baseline range and justified peak constraints | Review background subtraction and peak assignments. Request a main-text view, wider SI validation plot and fit summary. |
| LSV stability window | Potential, current, reference electrode, units and threshold | Check column mapping and threshold crossings. Create the main plot and inset. |

The default deliverable is an editable `.opju` project. For PNG or TIF, specify format, dimensions and resolution. Back up existing projects and check data columns, axes, units, legends and label overlap.

**Two plotting workflows**

- Raman fitting: inspect the baseline and adjacent bands across the wider range before fitting justified components. Show the target region in the paper and the full background treatment in the SI so readers can assess peak areas.
- LSV: verify scan direction and current units before locating the specified threshold crossing. Use the same data for the inset around the crossing.

Automation should write one column at a time, assign X/Y roles explicitly, preview in a temporary workspace and release the COM instance it created after saving.

> Example: Plot the attached LSV data with an inset near the threshold. Keep the template colors and raw worksheet, save a copy as LSV_review.opju and export a 600 dpi TIF.

## v1.1.1 · First writing calibration

[Seven parallel passages](training/calibration/round-01/强化训练语料.md) · [65 tracked changes](training/calibration/round-01/逐条分析.md) · [Evidence and rewrites](training/calibration/round-01/分析报告.md) · [Checks](training/calibration/round-01/)

Two abstract passages and one conclusion yielded 36 insertions and 29 deletions, grouped into 16 editorial decisions. Four methods passages serve as controls. The revised skill checks reagent roles, experimental conditions and evidence for mechanisms. It preserves unique results by default. For example, a temperature reported only for leaching must not be assigned to the optimum recovery efficiency.

<a id="training"></a>

## Training data and reproducibility

**[Training guide](训练流程指引.md)** covers [public verification](训练流程指引.md#verify) and [local updates](训练流程指引.md#update). Maintainers check DOIs, titles and hashes, separate SI from main text, and review human edits before changing rules. Archive verified inputs and regenerate the guide after validation.

[training](training/) contains evidence and analysis for calibrating writing rules. The workflow leaves model weights unchanged.

```mermaid
flowchart LR
 A["39 papers"] --> B["228 sections"] --> C["Year and JIF weighting"]
 D["189 revision analyses"] --> E["Review editorial intent"]
 C --> F["Review proposed rules"]
 E --> F
 F --> G["ge-lab-writing"] --> H["Portable guide"]
```

[Papers and 11 SI excerpts](training/data/) · [Revisions](training/data/revisions.md) · [8 cover-letter excerpts](training/data/letters.md) · [Paper weights](training/论文权重.csv) · [Phrase coverage](training/加权词组.csv)

Eleven papers from 2018 or earlier serve as historical comparisons. The analysis separates 27 research papers from one review. Each phrase counts once per paper, with a three-year half-life and within-corpus journal ranking. Letter excerpts overlap with revision records. Verify all 836 rows from the repository root with Python 3.11+.

```shell
python -X utf8 training/check_public.py
```

Use the [curated package](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.1/GEMScript-Training-v1.1.1.zip) to reproduce the statistics. Original files are separate [v1.1.0 assets](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/tag/v1.1.0). Consult the [file index](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/download/v1.1.0/GEMScript-Originals-Index.csv) and check permissions before reuse.

<a id="credits"></a>

## Contributors and maintenance

- [BadGuy-hang](https://github.com/BadGuy-hang) · Lab writing skill, training corpus, weighting and reproducibility tools.
- [xliu103](https://github.com/xliu103) · Energy materials writing, logic review, Origin plotting and [handover notes](energy-materials-paper-writing/xliu).

For feedback, include a redacted input, actual output, preferred revision and rationale. Keep AI drafts separate from human edits. After changing the main skill, run `python -X utf8 export_guide.py`, review the guide and commit by feature. See [maintenance](MAINTAINING.md) and [release notes](CHANGELOG.md).

<a id="papers"></a>

## Training Corpus & Representative Literature Sources

The manuscript blueprints, argumentation chains, and stylistic discipline in **GEMScript** were distilled from the following representative publications of **Prof. Xiang Ge's research group (Guizhou University)** (*corresponding author marked with* `*`):

### 1. *Advanced Materials* (2022) — Flagship Materials Framing
*DOI: [`10.1002/adma.202206797`](https://doi.org/10.1002/adma.202206797)*

- **Citation**: **X. Ge**, S. Cao, Z. Lv, Z. Zhu, Y. Tang, H. Xia, H. Zhang, J. Wei, W. Zhang, Y. Zhang, Y. Zeng, X. Chen, "Mechano-Graded Electrodes Mitigate the Mismatch between Mechanical Reliability and Energy Density for Foldable Lithium-Ion Batteries," *Advanced Materials*, **2022**, *34*, 2206797.
- **Distilled Paradigm**: Flagship journal framing, quantitative trade-off / figure-of-merit (FOM) decoupling, and mechanics-to-electrochemistry multiphysics narrative.

### 2. *Energy Storage Materials* (2021) — Energy Materials Full Article
*DOI: [`10.1016/j.ensm.2020.12.031`](https://doi.org/10.1016/j.ensm.2020.12.031)*

- **Citation**: X. Yan, T. Li, Y. Xiong, **X. Ge**\*, "Synchronized ion and electron transfer in a blue T-Nb₂O₅₋ₓ with solid-solution-like process for fast and high volumetric charge storage," *Energy Storage Materials*, **2021**, *36*, 213–221.
- **Distilled Paradigm**: Full-article section pacing, conceptual naming ("geometrical nano effect"), and rigorous in situ XRD/TEM + half-cell-to-full-cell evidence progression.

### 3. *ACS Energy Letters* (2023) — Rapid Letter Pacing & Physical Model
*DOI: [`10.1021/acsenergylett.3c00453`](https://doi.org/10.1021/acsenergylett.3c00453)*

- **Citation**: X. Yan, Y. He, X. Liu, S. Jing, J. Guan, W. Gao, S. Ray, Y. Xiong, T. Li, **X. Ge**\*, "Deterministic Effect of the Solid-State Diffusion Energy Barrier for a Charge Carrier on the Self-Discharge of Supercapacitors," *ACS Energy Letters*, **2023**, *8*(5), 2376–2384.
- **Distilled Paradigm**: High-density Letter structure, physical-model-driven mechanistic storytelling (solid-state diffusion barrier governing self-discharge), and tight sentence economy.

### 4. *Journal of Energy Chemistry* (2023) — Descriptor & Control Parity
*DOI: [`10.1016/j.jechem.2023.05.019`](https://doi.org/10.1016/j.jechem.2023.05.019)*

- **Citation**: S. Jing, X. Yan, Y. Xiong, T. Li, J. Xiong, T. Hu, Z. Wang, L. Lou, **X. Ge**\*, "Regulating the synergy coefficient of composite materials for alleviating self-discharge of supercapacitors," *Journal of Energy Chemistry*, **2023**, *84*, 34–40.
- **Distilled Paradigm**: Quantitative descriptor formulation (synergy coefficient), strict control-variable parity across material architectures, and balanced Results & Discussion logic.

### 5. *Journal of Energy Storage* (2026) — Conjugated Device Diagnostics
*DOI: [`10.1016/j.est.2026.123010`](https://doi.org/10.1016/j.est.2026.123010)*

- **Citation**: X. Liu, C. Chen, H. Ren, Y. Long, Q. Guo, L. Yang, **X. Ge**\*, "Suppressing self-discharge of vanadium based Na-supercapacitor based on conjugated device configuration," *Journal of Energy Storage*, **2026**, *172*, 123010.
- **Distilled Paradigm**: Conjugated pre-sodiated V₂O₅ Na-supercapacitor device configuration, Conway self-discharge mechanism diagnostics, and standardized electrochemical reporting.

---

Credit GEMScript, the version used and the papers you cite. Project code uses [MIT](LICENSE) and original documentation uses [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Third-party terms apply separately. See [licensing notes](NOTICE.md).

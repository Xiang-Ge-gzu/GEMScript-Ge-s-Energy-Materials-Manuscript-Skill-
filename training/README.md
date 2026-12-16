# GEMScript — Ge's Energy & Materials Manuscript (Skill)

> **AI Agent Skills for electrochemical energy storage & materials science**: automated OriginPro plotting, top-journal English manuscript drafting, and devil's-advocate logic & figure–text auditing.

[![Project](https://img.shields.io/badge/Project-GEMScript-1d4ed8.svg)](#about)
[![Agent Skills](https://img.shields.io/badge/Agent%20Skills-3%20Skills-0284c7.svg)](#skills-overview)
[![Domain](https://img.shields.io/badge/Domain-Electrochemical%20Energy%20Storage%20%26%20Materials-0f766e.svg)](#training-corpus--representative-literature-sources)
[![OriginPro](https://img.shields.io/badge/OriginPro-COM%20%2B%20LabTalk-ea580c.svg)](#3-origin-scientific-plotting)
[![License: MIT](https://img.shields.io/badge/License-MIT-16a34a.svg)](#license)

**English** | [简体中文](./README_zh.md)

---

## About

**GEMScript** (*Ge's Energy & Materials Manuscript (Skill)*) is an open-source collection of modular **AI Agent Skills** engineered for researchers in **electrochemical energy storage and materials science**—spanning batteries, supercapacitors, electrolyte design, electrode engineering, self-discharge mechanisms, and intercalation pseudocapacitance.

Unlike generic academic writing prompts, GEMScript distills peer-reviewed publication patterns from **Prof. Xiang Ge's research group (Guizhou University)** into executable `SKILL.md` specifications:

- **Top-Journal Domain Grounding**: Encodes structural blueprints, evidence chains, and stylistic discipline extracted directly from published articles in *Adv. Mater.*, *Energy Storage Mater.*, *ACS Energy Lett.*, *J. Energy Chem.*, and *J. Energy Storage*.
- **Figure-First Forensic Rigor**: Enforces verification of raw figures, SI tables, units, and physical/thermodynamic boundaries before editing prose—eliminating ungrounded speculation and AI-generated filler.
- **Reproducible Scientific Plotting**: Automates publication-grade OriginPro (`.opju`) data processing and figure assembly via Python `win32com` + LabTalk with built-in backups and visual delivery checklists.

---

## Workflow Overview

```mermaid
flowchart LR
    A["Raw Experimental Data & .opju"] --> B["origin-scientific-plotting<br/>Baseline, Deconvolution, LSV/CV/GCD/Ragone, Insets"]
    B --> C["energy-materials-paper-writing<br/>Journal Adaptation, 6-Stage Logic Chain, Academic Prose"]
    C --> D["逻辑自查<br/>6-Dimension Devil's-Advocate Audit & De-AI Polish"]
    D -- "Figure / Data Mismatch Found" --> B
    D -- "Passed All Checks" --> E["Submission-Ready Manuscript, SI & Origin Figures"]
```

---

## Skills Overview

| Skill | Specification | Core Role | Primary Triggers / Use Cases |
| :--- | :--- | :--- | :--- |
| **Energy & Materials Paper Writing** | [`energy-materials-paper-writing/SKILL.md`](./energy-materials-paper-writing/SKILL.md) | End-to-end English manuscript structuring, drafting, and journal-style polishing | Drafting outlines, Abstract, Introduction, Results & Discussion, and Conclusions targeting *Adv. Mater.*, *Energy Storage Mater.*, *J. Energy Chem.*, *ACS Energy Lett.*, and *J. Energy Storage* |
| **逻辑自查 (Logic & Forensic Audit)** | [`逻辑自查/SKILL.md`](./逻辑自查/SKILL.md) | Devil's-advocate paragraph-by-paragraph scientific logic audit, figure–text verification, and de-AI polishing | Auditing drafts for overclaiming, physical/thermodynamic flaws, paragraph balance, reviewer traps, and side-by-side EN/ZH revision |
| **Origin Scientific Plotting** | [`origin-scientific-plotting/SKILL.md`](./origin-scientific-plotting/SKILL.md) | Automated data processing and publication-grade OriginPro (`.opju`) graph generation via Python + `win32com` + LabTalk | Raman baseline & multi-peak deconvolution, LSV/CV/GCD/EIS/Ragone plotting, zoomed insets, legend/naming standardization |

---

## Skill Highlights

### 1. `energy-materials-paper-writing`
*Guidebook: [`energy-materials-paper-writing/SKILL.md`](./energy-materials-paper-writing/SKILL.md)*

- **Journal Genre Adaptation**: Distinct structural templates for flagship materials journals (*Adv. Mater.*), energy-chemistry full articles (*Energy Storage Mater.*, *J. Energy Chem.*, *J. Energy Storage*), and rapid letters (*ACS Energy Lett.*).
- **Proven Section Blueprints**:
  - **Abstract**: 6-step funnel (150–220 words).
  - **Introduction**: 3–4 paragraph inverted pyramid with trade-off / decoupling framing (no author-by-author laundry lists).
  - **Results & Discussion**: 6-stage evidence chain (`Model → Simulation → Synthesis/Control Parity → Half-Cell → Full-Device & Mechanism → Standardized Benchmarking & Practical Demo`).
  - **Conclusion**: Single-paragraph 4-step synthesis (120–180 words).
- **Language Discipline & Pre-Submission Checklist**: Functional tense allocation, active/passive voice ratios, sentence-length rhythm (20–26 words average), 18 core writing rules, and an 8-point self-check list.

### 2. `逻辑自查` (Scientific Logic & Forensic Audit)
*Guidebook: [`逻辑自查/SKILL.md`](./逻辑自查/SKILL.md)*

- **Figure-First Forensic Protocol**: Always inspects source figures, SI plots, fitting tables, and prior sections before auditing prose—eliminating silent figure–text mismatches.
- **Six Audit Dimensions**:
  - **Physical & Thermodynamic Rigor**: Flags conceptual boundary errors, unmeasured overclaiming (e.g., asserting unmeasured viscosity, rheology, or CEI/SEI), and symmetric thermodynamic contradictions.
  - **Structural Independence & Flow**: Enforces one clear sub-argument per paragraph, balanced main-vs-SI emphasis, and closed-loop argument transitions.
  - **Forensic Figure–Text Consistency**: Checks curve colors, legend assignments, units (`m` vs. `M`, `μA` vs. `mA`, `Voltage` vs. `Potential`), R² values, subpanel order, and ghost methods.
  - **Pre-Emptive Reviewer Defense**: Standardizes electrode naming, mathematical inequality direction for negative binding energies, and one-sentence shields for common reviewer questions.
  - **De-AI Academic Prose**: Removes theatrical filler phrases, adverb crutches (`Crucially,`, `Notably,`, `Remarkably,`), and repetitive `To + verb` paragraph openings.
  - **Standardized Delivery**: Outputs a severity-ranked issue list, side-by-side revised English + Chinese translation, and explicit author-confirmation items before modifying manuscript files.

### 3. `origin-scientific-plotting`
*Guidebook: [`origin-scientific-plotting/SKILL.md`](./origin-scientific-plotting/SKILL.md)*

- **Safe Non-Destructive Automation**: Auto-backups before touching source `.opju` files, isolates processing in temporary workspace folders, runs visual preview checks, and prevents background `Origin64.exe` zombie locks via clean `atexit` COM shutdown.
- **Battle-Tested COM & LabTalk Engineering Rules**: 1D column-wise data injection (zero transposition bugs), explicit X/Y column typing, strict short-name rules, publication-grade Arial bold enclosed axes, pixel-aligned native legends, semi-transparent filled peaks, and collision-free dual-layer zoomed insets.
- **Standardized Workflows**:
  - **Workflow A**: Raman linear baseline anchoring + wide-range simultaneous Pseudo-Voigt/Gaussian deconvolution + dual main/SI figure delivery.
  - **Workflow B**: Forensic LSV / electrochemical stability window verification, forward-scan extraction, unified naming/color palette, and main + zoomed inset layout.
- **Delivery Verification**: 8-point visual & data checklist executed prior to saving the final `.opju`.

---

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

## Repository Structure

```text
GEMScript/
├── .gitattributes
├── .gitignore
├── HANDOVER.md
├── LICENSE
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

## Quick Start

### 1. Install GEMScript

Clone this repository into your AI coding agent's global skills directory (for example, `~/.gemini/config/skills/` or your workspace `.agents/skills/` folder):

```bash
git clone https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-.git ~/.gemini/config/skills
```

Or copy the individual skill folders (`energy-materials-paper-writing/`, `逻辑自查/`, `origin-scientific-plotting/`) into your existing skills root so each skill remains at `<skills-root>/<skill-name>/SKILL.md`.

### 2. Prerequisites

- **`energy-materials-paper-writing` & `逻辑自查`**: No external software dependencies; works out of the box with any agent supporting the `SKILL.md` specification.
- **`origin-scientific-plotting`** *(Windows only)*:
  - Installed **OriginPro** (registered COM automation server)
  - Python 3.8+ with:
    ```bash
    pip install pywin32 numpy scipy
    ```

---

## Usage Examples

Once installed, the agent automatically discovers and activates the matching skill based on your request, or you can invoke them explicitly:

- **Drafting or Polishing a Manuscript Section** (`energy-materials-paper-writing`):
  > "Use `energy-materials-paper-writing` to draft Section 3.1 targeting *Energy Storage Materials* based on Fig. 1 and Fig. 2, following the 6-stage evidence chain."
- **Running a Devil's-Advocate Audit** (`逻辑自查`):
  > "Apply `逻辑自查` to Section 3 of my manuscript. Check every claim against Fig. 1–4 and SI data, flag any ungrounded speculation or missing citations, and provide revised English with Chinese comparison."
- **Automating OriginPro Plotting** (`origin-scientific-plotting`):
  > "Use `origin-scientific-plotting` to perform linear baseline subtraction and 4-peak Gaussian O–H deconvolution on `Raman.opju`, generate both main and SI validation graphs with R² labels, and back up the original file first."
- **Full Combined Pipeline**:
  > "First verify and re-plot the LSV and Ragone figures in `.opju` with `origin-scientific-plotting`, then sync the quantitative numbers into Results & Discussion with `energy-materials-paper-writing`, and finally run a full-manuscript pass with `逻辑自查`."

---

## Customization & Contributing

Each skill is defined as a self-contained Markdown specification (`SKILL.md`) with YAML frontmatter (`name` and `description`):

1. Edit any `SKILL.md` directly to add lab-specific naming conventions, journal formatting preferences, or new Origin LabTalk templates.
2. When contributing new skills or improvements, keep domain rules generalizable (avoid hardcoding unpublished manuscript data or machine-specific local paths).

---

## Citation

If **GEMScript** assists your manuscript preparation or scientific plotting workflow, please acknowledge the repository and cite the relevant domain papers from Prof. Xiang Ge's group listed above:

```bibtex
@misc{gemscript2026,
  title  = {GEMScript: Ge's Energy \& Materials Manuscript (Skill)},
  author = {Ge Research Group, Guizhou University},
  year   = {2026},
  howpublished = {\url{https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-}}
}
```

---

## License

This project is licensed under the [MIT License](https://opensource.org/licenses/MIT). Feel free to use, adapt, and share for academic research.

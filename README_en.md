# GEMScript · Development Edition

[![Stage](https://img.shields.io/badge/Stage-Dev%20Edition-d97706.svg)](VERSION)
[![Version](https://img.shields.io/badge/Version-v0.1.0--workspace--isolation-2563eb.svg)](CHANGELOG.md)
[![AI Governance](https://img.shields.io/badge/AI%20Governance-AGENTS.md%20%2B%20CI-0f766e.svg)](AGENTS.md)
[![Architecture](https://img.shields.io/badge/Architecture-Progressive%20Disclosure-7c3aed.svg)](MAINTAINING.md)
[![License](https://img.shields.io/badge/License-MIT%20%2B%20CC%20BY%204.0-16a34a.svg)](NOTICE.md)

[简体中文](README.md) · **English** · [Changelog](CHANGELOG.md) · [AI Charter](AGENTS.md) · [Maintaining Guide](MAINTAINING.md)

> [!TIP]
> **New Collaborators Start Here · Why Is This Page Short? (Progressive Disclosure)**  
> Every human- or AI-facing core file (`README`, `CHANGELOG`, `AGENTS.md`, `VERSION`, `MAINTAINING.md`) follows **Progressive Disclosure (conclusions & roadmaps up front → expand folds for rules → open only the specific subfolder file you need)**—helping newcomers orient in 30 seconds and keeping AI context lean.
>
> **Active Stage: Development Edition (`v0.1.0-workspace-isolation`)** — Legacy v1.x skills and usage manuals live inside each contributor's workspace below. Once refactoring converges into the official release (`v1.0.0-<brief-slug>`), the root README will switch to a user-facing product guide.

## Quick Navigation

| What you need | Go directly to |
| :--- | :--- |
| **Legacy v1.x skills & docs** | `contributors/BadGuy-hang/` ([EN](contributors/BadGuy-hang/README.md) · [中文](contributors/BadGuy-hang/README_zh.md)) · `contributors/xliu103/` ([EN](contributors/xliu103/README.md) · [中文](contributors/xliu103/README_zh.md)) · [Releases](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases) |
| **Version & change index** | [CHANGELOG.md](CHANGELOG.md) · Active [VERSION](VERSION) (self-describing `stage.milestone.patch-summary`) |
| **AI rules & automated PR checks** | [AGENTS.md](AGENTS.md) (auto-loaded, ~520 tokens) · [CLAUDE.md](CLAUDE.md) · [CI Check](.github/workflows/repo-check.yml) |
| **Full governance & licensing** | [MAINTAINING.md](MAINTAINING.md) · [.github/CODEOWNERS](.github/CODEOWNERS) · [LICENSE](LICENSE) / [NOTICE.md](NOTICE.md) |

### Roadmap 1: Development Governance & Refactoring Roadmap

```mermaid
flowchart LR
    P1["v0.1 · Isolation & AI Governance<br/>contributors/ · AGENTS.md · CI Gate"] --> P2["v0.2 · Benchmarking & Convergence<br/>Compare Writing Flows · Official skills/"]
    P2 --> P3["v0.3 · Corpus Decoupling & Export<br/>Separate Large Corpus · Unified Guide"]
    P3 --> GA["v1.0.0-xxx · Official Release<br/>Switch README to Product Guide"]
```

### Roadmap 2: Official v1.0 Expected Feature Roadmap

```mermaid
flowchart LR
    D["Raw Data / .opju"] --> F1["Plotting Skill<br/>Automated OriginPro Figures & Checks"]
    F1 --> F2["Writing & Polish Skill<br/>Journal Structure · Ge Lab Style · Letters"]
    F2 --> F3["Devil's-Advocate Audit Skill<br/>Figure–Text Check · Rigor & De-AI"]
    F3 -- "Data/Figure Mismatch" --> F1
    F3 -- "Verified" --> OUT["Dual-Channel Delivery<br/>Local AI Skills + Portable Web Guide"]
```

---

## Expand on Demand (Click to Read Specific Rules)

<details>
<summary><b>1. Goals & 3-Layer Progressive Structure</b> — Dual-channel delivery · Lean design for humans & AI</summary>

**GEMScript** (*Ge's Energy & Materials Manuscript Skill*, Prof. Xiang Ge's Group, Guizhou University) aims to deliver a **maintainable, dual-channel scientific writing & plotting skill suite designed for effortless reading by both humans and AI agents**:

- **Dual-Channel Delivery**: Local AI coding agent `SKILL.md` directories (Antigravity / Claude Code / Codex / Trae / Cursor) as primary, plus auto-exported single-file Markdown guides for web chat tools (ChatGPT / Gemini / DeepSeek).
- **3-Layer Information Structure**:
  1. **Landing Overview** (`README.md`, `README_en.md`, `AGENTS.md`, `VERSION`): conclusions, roadmaps, and routing links at a glance;
  2. **Folds & Indexes** (`CHANGELOG.md`, collapsible sections, `SKILL.md` entries): concise bullets and task pointers;
  3. **Targeted Subfolder Details** (`contributors/*`, `references/*`, detailed reports): opened only for the specific module you are working on.

</details>

<details>
<summary><b>2. Collaborator Standards & Root Directory Rules</b> — 5-step branch/PR flow · Root allowlist · Confidentiality gate</summary>

### 2.1 Branch & PR Workflow
1. **Use your own branch (never push directly to `main`)**: `main` is protected; commit human and AI edits to your dedicated branch (`Ge-Xiang-branch`, `dev-<name>`).
2. **Sync `main` before starting**: Merge the latest `main` into your branch before new work.
3. **Open a Pull Request**: Create a PR to `main`, wait for green GitHub Actions checks and advisor approval.
4. **Resolve conflicts cleanly**: Inspect `<<<<<<<` / `>>>>>>>` branch markers, confirm if uncertain, and remove all conflict markers before committing.
5. **Respect workspace boundaries (relaxed synergy)**: Keep daily work inside your own `contributors/<account>/` folder. Concise root `CHANGELOG.md` / `README` updates may be included in your PR (`.github/CODEOWNERS` notifies the advisor automatically). Never modify another contributor's folder without coordination.

### 2.2 Root Allowlist (Enforced by CI)
Only project-level essentials may live at repository root:
- **Core Docs**: `README.md` (default Chinese), `README_en.md` (English), `CHANGELOG.md`, `MAINTAINING.md`, `VERSION`
- **AI & Automation**: `AGENTS.md`, `CLAUDE.md`, `.github/` (`CODEOWNERS` + `copilot-instructions.md` + `workflows/repo-check.yml`)
- **Legal & Guardrails**: `LICENSE`, `NOTICE.md`, `.gitignore`, `.gitattributes`
- **Contributor Container**: `contributors/` (`BadGuy-hang/`, `xliu103/`, and future collaborators)

### 2.3 Confidentiality & Integrity Invariants
- Never commit unpublished research data, sample codes, raw `.opju`/`.docx`/`.pdf`/`.xlsx` files, secrets, or concrete local paths (`C:\Users\<username>\`).
- Every `SKILL.md` must keep valid YAML frontmatter (`name:` and `description:`), with zero broken relative links.

</details>

<details>
<summary><b>3. Built-In AI Governance, Auto-Versioning & Unified Descriptions</b> — <code>AGENTS.md</code> + CI · <code>v0/v1.x.y-&lt;slug&gt;</code></summary>

Two-layer governance—auto-loaded [AGENTS.md](AGENTS.md) (+ [CLAUDE.md](CLAUDE.md) / [.github/copilot-instructions.md](.github/copilot-instructions.md)) and GitHub Actions [repo-check.yml](.github/workflows/repo-check.yml)—ensures every collaborator's AI assistant follows identical rules:

### 3.1 Progressive Anatomy of `VERSION` & Artifact Filenames
`VERSION` encodes **stage (`0`/`1`) → milestone.patch → 1-phrase summary** (`VERSION` omits `v`; Git tags, release archives `GEMScript-v<VERSION>.zip`, and standalone notes `v<VERSION>.md` prefix `v`):

| Stage | Scope | Format | Example |
| :--- | :--- | :--- | :--- |
| **Dev Edition** | Refactor / milestone / notable update | `v0.MINOR.PATCH-<brief-slug>` | `v0.1.0-workspace-isolation` |
| **Dev Edition** | Tiny fix (typo, single link, micro tweak) | `v0.MINOR.PATCH-minor-patch` | `v0.1.1-minor-patch` |
| **Official Release** | Official launch & features (avoids legacy tags) | `v1.MINOR.PATCH-<brief-slug>` | `v1.0.0-unified-release` |
| **Official Release** | Tiny fix | `v1.MINOR.PATCH-minor-patch` | `v1.0.1-minor-patch` |

- Except trivial fixes suffixed `minor-patch`, AI always appends a 1–4 word lowercase kebab-case summary. Routine PRs log under `CHANGELOG.md` `## Unreleased` without bumping `VERSION` to avoid multi-PR conflicts.

### 3.2 Unified Description Formats (AI-Enforced)
- **Changelog bullet**: `- **[Scope/Module]** <1-sentence verb-first summary> ([detail link if any])` (heavy details stay linked in subfolder docs; legacy `v1.0.0–v1.1.2` stay compact links).
- **Commit message**: `<type>(v<VERSION>): <concise summary>` (`feat` / `fix` / `refactor` / `docs` / `chore`).
- **PR description (4 items)**: (1) affected scope, (2) concise summary matching `CHANGELOG.md`, (3) linked detail docs (if any), (4) redaction & self-check status.

</details>

<details>
<summary><b>4. How to Review Changelogs & Pull Requests in 1 Minute</b> — 3-step checklist</summary>

1. **Check Automated Gate First**: Confirm **Repo Governance Check** is green on the PR (root allowlist, banned files, `VERSION` regex, YAML frontmatter, zero dead links, no local path leaks, concise landing pages).
2. **Scan [CHANGELOG.md](CHANGELOG.md)**: Verify the version suffix (`<brief-slug>` / `minor-patch`), concise 1–2 line bullets, and `VERSION` alignment if bumped.
3. **Inspect Only the Changed Files**: Open only the specific skill files or linked detail reports modified in the PR inside `contributors/<account>/` to check scientific rigor and confidentiality before merging.

</details>

---

Code: [MIT](LICENSE) · Original docs: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · Third-party boundaries: [NOTICE.md](NOTICE.md).

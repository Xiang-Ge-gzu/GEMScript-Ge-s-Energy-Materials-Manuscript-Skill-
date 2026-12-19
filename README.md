# GEMScript · Development Edition

[![Stage](https://img.shields.io/badge/Stage-Dev%20Edition-d97706.svg)](VERSION)
[![Version](https://img.shields.io/badge/Version-v0.1.0--workspace--isolation-2563eb.svg)](CHANGELOG.md)
[![AI Governance](https://img.shields.io/badge/AI%20Governance-AGENTS.md%20%2B%20CI-0f766e.svg)](AGENTS.md)
[![Architecture](https://img.shields.io/badge/Architecture-Progressive%20Disclosure-7c3aed.svg)](MAINTAINING.md)
[![License](https://img.shields.io/badge/License-MIT%20%2B%20CC%20BY%204.0-16a34a.svg)](NOTICE.md)

**English** · [简体中文](README_zh.md) · [Changelog](CHANGELOG.md) · [AI Charter](AGENTS.md) · [Maintaining Guide](MAINTAINING.md)

> [!TIP]
> **New Collaborators Start Here · Built on Progressive Disclosure**  
> Every human- or AI-facing file in this repository (`README`, `CHANGELOG`, `AGENTS.md`, `VERSION`, `MAINTAINING.md`) uses **Progressive Disclosure (1-line summary first → expand folds or click deeper docs only when needed)**—so newcomers grasp the repo in 30 seconds and AI assistants avoid context overload.
>
> **Active Stage: Development Edition (`v0.1.0-workspace-isolation`)** — Legacy v1.x features and usage manuals live inside each contributor's workspace below. Once refactoring converges into the official release (`v1.0.0-<brief-slug>`), this root README will switch to a user-facing product guide.

## Quick Navigation

| What you need | Go directly to |
| :--- | :--- |
| **Legacy v1.x skills & docs** | `contributors/BadGuy-hang/` ([EN](contributors/BadGuy-hang/README.md) · [中文](contributors/BadGuy-hang/README_zh.md)) · `contributors/xliu103/` ([EN](contributors/xliu103/README.md) · [中文](contributors/xliu103/README_zh.md)) · [Releases](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases) |
| **Version & change index** | [CHANGELOG.md](CHANGELOG.md) · Active [VERSION](VERSION) (self-describing `stage.milestone.patch-summary`) |
| **AI rules & automated PR checks** | [AGENTS.md](AGENTS.md) (auto-loaded, < 600 tokens) · [CLAUDE.md](CLAUDE.md) · [CI Check](.github/workflows/repo-check.yml) |
| **Full governance & licensing** | [MAINTAINING.md](MAINTAINING.md) · [.github/CODEOWNERS](.github/CODEOWNERS) · [LICENSE](LICENSE) / [NOTICE.md](NOTICE.md) |

---

## Expand on Demand (Click to Read Rules & Roadmap)

<details>
<summary><b>1. Development Goals & Roadmap</b> — Dual-channel delivery · Progressive Disclosure for humans & AI · Phase 1 → v1.0.0</summary>

**GEMScript** (*Ge's Energy & Materials Manuscript Skill*, Prof. Xiang Ge's Group, Guizhou University) aims to deliver a **maintainable, dual-channel scientific writing & plotting skill suite where every layer obeys Progressive Disclosure for both humans and AI agents**:

- **Dual-Channel Delivery**: Local AI coding agent `SKILL.md` directories (Antigravity / Claude Code / Codex / Trae / Cursor) as primary, plus auto-exported single-file Markdown guides for web chat tools (ChatGPT / Gemini / DeepSeek).
- **3-Layer Progressive Disclosure**: `L0 Single-Screen Hub (README / AGENTS.md / VERSION)` → `L1 Collapsible Index & Router (CHANGELOG / SKILL.md)` → `L2 On-Demand Details (contributors/* / references/* / reports)`.

| Phase | Version Pattern | Core Objective |
| :--- | :--- | :--- |
| **Phase 1 (Current)** | `v0.1.0-workspace-isolation` | Isolate `contributors/` workspaces, remove duplicates, launch Dev-Edition hub, cross-AI charter & PR CI checks |
| **Phase 2** | `v0.2.0-<slug>` | Benchmark overlapping writing skills on real manuscripts and converge into a unified official `skills/` architecture |
| **Phase 3** | `v0.3.0-<slug>` | Decouple large full-text corpora and one-off local scripts from the public repo; unify cross-platform guide export |
| **Official Release** | `v1.0.0-<brief-slug>` | Ship official `skills/` & web guides; switch root README to user-facing docs (suffix avoids legacy `v1.0.0–v1.1.2` tags) |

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
- **Governance Docs**: `README.md`, `README_zh.md`, `CHANGELOG.md`, `MAINTAINING.md`, `VERSION`
- **AI & Automation**: `AGENTS.md`, `CLAUDE.md`, `.github/` (`CODEOWNERS` + `workflows/repo-check.yml`)
- **Legal & Guardrails**: `LICENSE`, `NOTICE.md`, `.gitignore`, `.gitattributes`
- **Contributor Container**: `contributors/` (`BadGuy-hang/`, `xliu103/`, and future collaborators)

### 2.3 Confidentiality & Integrity Invariants
- Never commit unpublished research data, sample codes, raw `.opju`/`.docx`/`.pdf`/`.xlsx` files, secrets, or concrete local paths (`C:\Users\<username>\`).
- Every `SKILL.md` must keep valid YAML frontmatter (`name:` and `description:`), with zero broken relative links.

</details>

<details>
<summary><b>3. Built-In AI Governance, Auto-Versioning & Unified Descriptions</b> — <code>AGENTS.md</code> + CI · <code>v0/v1.x.y-&lt;slug&gt;</code></summary>

Two-layer governance—auto-loaded [AGENTS.md](AGENTS.md) (+ [CLAUDE.md](CLAUDE.md)) and GitHub Actions [repo-check.yml](.github/workflows/repo-check.yml)—ensures every collaborator's AI assistant follows the exact same rules:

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
- **Changelog bullet**: `- **[Scope/Module]** <1-sentence verb-first summary> ([detail link if any])` (heavy details stay linked in L2; legacy `v1.0.0–v1.1.2` stay compact links).
- **Commit message**: `<type>(v<VERSION>): <concise summary>` (`feat` / `fix` / `refactor` / `docs` / `chore`).
- **PR description (4 items)**: (1) affected scope, (2) concise summary matching `CHANGELOG.md`, (3) linked L2 details, (4) redaction & self-check status.

</details>

<details>
<summary><b>4. How to Review Changelogs & Pull Requests</b> — 3-step, 1-minute progressive checklist</summary>

1. **L0 Automated Gate**: Confirm **Repo Governance Check** is green on the PR (root allowlist, banned files, `VERSION` regex, YAML frontmatter, zero dead links, no local path leaks).
2. **L1 Scan [CHANGELOG.md](CHANGELOG.md)**: Verify the version suffix (`<brief-slug>` / `minor-patch`), concise 1–2 line bullets without root bloat, and `VERSION` alignment.
3. **L2 Targeted Deep Dive**: Inspect only changed files or linked L2 reports inside `contributors/<account>/` for scientific rigor and confidentiality before merging.

</details>

---

Code: [MIT](LICENSE) · Original docs: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) · Third-party boundaries: [NOTICE.md](NOTICE.md).

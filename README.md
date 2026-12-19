# GEMScript · Development Edition

[![Stage](https://img.shields.io/badge/Stage-Development%20Edition-d97706.svg)](#1-development-goals--roadmap)
[![Version](https://img.shields.io/badge/Version-v0.1.0--workspace--isolation-2563eb.svg)](CHANGELOG.md)
[![AI Governance](https://img.shields.io/badge/AI%20Governance-AGENTS.md%20%2B%20GitHub%20Actions-0f766e.svg)](#3-built-in-ai-governance-auto-versioning--changelog-protocol)
[![Architecture](https://img.shields.io/badge/Architecture-Progressive%20Disclosure-7c3aed.svg)](#1-development-goals--roadmap)
[![License](https://img.shields.io/badge/License-MIT%20%2B%20CC%20BY%204.0-16a34a.svg)](NOTICE.md)

**English** · [简体中文](README_zh.md) · [Changelog](CHANGELOG.md) · [Maintaining Guide](MAINTAINING.md) · [AI Charter](AGENTS.md)

> [!IMPORTANT]
> **This repository is currently in its Development Edition (`v0.x.y-*`) refactoring phase.**  
> - **Looking for v1.x features and usage manuals?** Detailed skill guides, installation steps, and training tools are preserved in each contributor's workspace README below.  
> - **Post-dev transition:** Once refactoring converges and the official release (`v1.0.0-<brief-slug>`) ships, the root `README.md` and `README_zh.md` will transition back to user-facing product & feature introductions, while development rules remain in [MAINTAINING.md](MAINTAINING.md).

---

## Quick Links: Legacy Features & Contributor Workspaces

| Workspace | Owner | Included Legacy Skills & Assets | Feature Docs |
| :--- | :--- | :--- | :--- |
| **`contributors/BadGuy-hang/`** | [@BadGuy-hang](https://github.com/BadGuy-hang) | `ge-lab-writing` (v1.1.2 on-demand lab writing skill), portable single-file guide, 39-paper curated corpus & verification scripts | [English](contributors/BadGuy-hang/README.md) · [中文说明](contributors/BadGuy-hang/README_zh.md) · [Project Map](contributors/BadGuy-hang/项目导航.md) · [v1.x Archive Changelog](contributors/BadGuy-hang/CHANGELOG_v1.md) |
| **`contributors/xliu103/`** | [@xliu103](https://github.com/xliu103) | `energy-materials-paper-writing`, `逻辑自查` (logic audit), `origin-scientific-plotting` (3-skill suite distilled from 5 representative papers) | [English](contributors/xliu103/README.md) · [中文说明](contributors/xliu103/README_zh.md) · [Handover Guide](contributors/xliu103/HANDOVER.md) |

> Historical public release packages (v1.1.0 – v1.1.2) remain available under [GitHub Releases](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases).

---

## 1. Development Goals & Roadmap

**GEMScript** (*Ge's Energy & Materials Manuscript Skill*, Prof. Xiang Ge's Research Group, Guizhou University) aims to deliver a **maintainable, dual-channel scientific writing & plotting skill suite built on Progressive Disclosure Architecture for both humans and AI agents**:

- **Dual-Channel Delivery**: Local AI coding agent `SKILL.md` directories (Antigravity / Claude Code / Codex / Trae / Cursor) as the primary channel, paired with auto-exported single-file Markdown guides for web chat platforms (ChatGPT / Gemini / DeepSeek).
- **Progressive Disclosure for Humans & AI**:
  ```mermaid
  flowchart LR
      L0["L0 · Root Hub<br/>README / AGENTS.md<br/>30-second scan of goals & rules"] --> L1["L1 · Index & Router<br/>CHANGELOG / SKILL.md entry<br/>Task-scoped links & token control"]
      L1 --> L2["L2 · On-Demand Details<br/>references/ / Workspace docs / Reports<br/>Loaded only when needed"]
  ```
  - **For Humans**: Root landing pages and changelogs stay concise and scannable; deep technical reports, regression tables, and archived specs live in lower layers linked on demand.
  - **For AI Agents**: Lightweight entry files route agents strictly to relevant modules, preventing context bloat and attention drift.

### Milestones

| Phase | Version Pattern | Core Objective |
| :--- | :--- | :--- |
| **Phase 1 (Current)** | `v0.1.0-workspace-isolation` | Isolate contributor workspaces under `contributors/`, remove duplicates, establish Dev-Edition hub, cross-AI governance & CI guardrails |
| **Phase 2** | `v0.2.0-<slug>` | Benchmark overlapping writing skills on real manuscripts and converge into a unified official `skills/` architecture |
| **Phase 3** | `v0.3.0-<slug>` | Decouple large full-text paper corpora and one-off local scripts from the public skill repository; unify cross-platform guide exports |
| **Official Release** | `v1.0.0-<brief-slug>` | Ship converged `skills/` and auto-exported guides; transition root README to user-facing feature docs (suffix cleanly avoids legacy `v1.0.0–v1.1.2` tags) |

---

## 2. Collaborator Standards

### 2.1 Branch & Pull Request Workflow

1. **Use your own branch (never push directly to `main`)**: `main` is protected. Commit all human and AI-assisted edits to your dedicated branch (e.g., `Ge-Xiang-branch`, `dev-<name>`).
2. **Sync `main` before starting**: Pull/merge the latest `main` into your branch before starting new work.
3. **Submit a Pull Request**: Open a PR from your branch to `main` with a clear title. Merge only after GitHub Actions passes and advisor review is approved.
4. **Resolve conflicts carefully**: Inspect branch markers (`<<<<<<<` / `>>>>>>>`), confirm with the group if uncertain, and remove all conflict markers before committing.
5. **Respect workspace boundaries (relaxed synergy)**: Keep daily skill/script/doc edits inside your own `contributors/<account>/` directory. You may include concise root `CHANGELOG.md` / `README` updates in your PR (`.github/CODEOWNERS` automatically requests advisor review). Never edit another contributor's folder without coordination.

### 2.2 Root Directory Allowlist

During the Development Edition, the repository root strictly permits only project-level governance essentials (enforced automatically by GitHub Actions):

| Allowed Root Entry | Role | Maintenance Rule |
| :--- | :--- | :--- |
| `README.md` / `README_zh.md` | L0 Dev Hub | Bilingual dev standards & roadmap; keep concise and synced |
| `CHANGELOG.md` | L1 Release Index | Progressive-disclosure summary + links to deep-dive logs |
| `MAINTAINING.md` | L2 Governance Spec | Detailed versioning, release, and progressive-disclosure procedures |
| `VERSION` | Metadata | Single-line active version string matching CI regex |
| `AGENTS.md` / `CLAUDE.md` | AI Charter | Cross-AI instructions (`< 1,000 tokens`) + thin Claude Code pointer |
| `LICENSE` / `NOTICE.md` | Licensing | MIT (code) + CC BY 4.0 (original docs) scope & third-party boundaries |
| `.gitignore` / `.gitattributes` | Repo Guardrails | Research-safety blacklist & cross-platform LF line endings |
| `.github/` | Automation | `CODEOWNERS` review routing + `workflows/repo-check.yml` PR checks |
| `contributors/` | Workspaces | Isolated per-contributor folders (`BadGuy-hang/`, `xliu103/`, etc.) |

### 2.3 Confidentiality & Hygiene Invariants

- Never commit unpublished research data, sample codes, raw `.opju`/`.docx`/`.pdf`/`.xlsx` files, secrets, or local absolute paths (e.g., `C:\Users\<username>\`).
- Every `SKILL.md` must keep valid YAML frontmatter (`name` and `description`), and all relative Markdown links must resolve without dead links.

---

## 3. Built-In AI Governance, Auto-Versioning & Changelog Protocol

This Development Edition ships with **two-layer AI governance** so every collaborator's AI assistant follows identical rules:

- **Auto-Loaded AI Charter**: [AGENTS.md](AGENTS.md) is loaded automatically by Antigravity, Codex, Trae, Cursor, and compatible agents; [CLAUDE.md](CLAUDE.md) points Claude Code directly to `AGENTS.md` with zero duplication.
- **Automated PR Guardrails**: Every PR to `main` triggers [repo-check.yml](.github/workflows/repo-check.yml) on GitHub Actions, validating 6 invariants automatically: root directory allowlist, forbidden research file extensions, `VERSION` regex, `SKILL.md` YAML frontmatter, zero broken relative Markdown links, and local absolute path leak checks.

### 3.1 AI Auto-Generated Version Naming Standard

Every version string (`VERSION`), Git tag (`v`-prefixed), release package filename, and version note filename follows a single descriptive convention:

| Stage | Change Scope | Naming Format | Examples | Rule |
| :--- | :--- | :--- | :--- | :--- |
| **Dev Edition** | **Refactor / Milestone / Notable Update** | `v0.MINOR.PATCH-<brief-slug>` | `v0.1.0-workspace-isolation`<br>`v0.2.0-skill-convergence` | AI appends a 1–4 word lowercase kebab-case summary describing what changed |
| **Dev Edition** | **Tiny Fix** (typo, single link, micro tweak) | `v0.MINOR.PATCH-minor-patch` | `v0.1.1-minor-patch` | Tiny patches always use the fixed suffix `minor-patch` |
| **Official Release** | **Official Launch & Feature Releases** | `v1.MINOR.PATCH-<brief-slug>` | `v1.0.0-unified-release`<br>`v1.1.0-eis-plotting` | Starts official numbering at `1.0.0` while avoiding collisions with legacy `v1.0.0–v1.1.2` tags |
| **Official Release** | **Tiny Fix** | `v1.MINOR.PATCH-minor-patch` | `v1.0.1-minor-patch` | Fixed suffix `minor-patch` for trivial fixes |

### 3.2 Unified AI Description & Changelog Protocol (Progressive Disclosure)

Whenever any collaborator updates the repository with an AI assistant, [AGENTS.md](AGENTS.md) enforces one consistent specification across versioned filenames, commits, PR descriptions, and changelogs:

1. **Unified Versioned Artifact Naming (`v<VERSION>`)**: Git tags (`v<VERSION>`), release packages (`GEMScript-v<VERSION>.zip`), and standalone version reports (`v<VERSION>.md`) all reuse the exact `VERSION` string (with `-<brief-slug>` or `-minor-patch`).
2. **Unified Changelog Bullet Format**: For routine PRs, AI appends **1–2 concise lines** under `## Unreleased` in root [CHANGELOG.md](CHANGELOG.md) without bumping `VERSION` (preventing parallel PR version conflicts):
   `- **[Scope/Module]** <1-sentence verb-first summary of what changed & why> ([detail link if any])`
3. **Unified Commit & PR Descriptions**:
   - **Commit message**: `<type>(v<VERSION>): <concise summary>` (`feat` / `fix` / `refactor` / `docs` / `chore`).
   - **PR description**: Always include (1) affected scope (`contributors/<account>/` or root), (2) concise summary matching `CHANGELOG.md`, (3) linked L2 details (if any), and (4) redaction/self-check status.
4. **Version Cut / Milestone Merge**: AI promotes `Unreleased` into `## v<VERSION> · YYYY-MM-DD — <1-line summary>` and updates `VERSION`; heavy details stay linked in lower layers, and legacy `v1.0.0 – v1.1.2` entries remain compact index links.

---

## 4. How to Review Changelogs & Pull Requests

Follow this **3-step progressive review checklist** (typically 1–2 minutes per PR):

1. **L0 Automated Gate**: Confirm **Repo Governance Check** is green on the PR (verifies root allowlist, no forbidden files, valid `VERSION`, intact YAML frontmatter, zero dead links, and no local path leaks).
2. **L1 Changelog Review ([CHANGELOG.md](CHANGELOG.md))**:
   - Check that the version suffix (`<brief-slug>` or `minor-patch`) accurately matches the scope of change;
   - Verify entries stay concise (1–2 lines) with heavy details linked rather than pasted into root;
   - Verify `VERSION` matches the top version entry if bumped.
3. **L2 Targeted Deep Dive**: Open only the changed `SKILL.md`, script, or linked detailed report inside `contributors/<account>/` to verify scientific rigor and confidentiality before approving the merge.

---

## 5. Maintenance & Licensing

- See [MAINTAINING.md](MAINTAINING.md) for full governance & official-release transition steps, and [CHANGELOG.md](CHANGELOG.md) for version history.
- Original project code is licensed under [MIT](LICENSE); original documentation is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [NOTICE.md](NOTICE.md) for third-party boundaries.

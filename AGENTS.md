# GEMScript · AI Agent Collaboration Charter (`AGENTS.md`)

> Read this file first before making any edit. Every AI collaborator (Antigravity / Codex / Claude Code / Trae / Cursor) must obey identical versioning, description, and **Progressive Disclosure** standards.

## 1. Repository State & Architecture
- **Stage**: Development Edition (`v0.x.y-*`). Official releases will start at `v1.0.0-<brief-slug>` (never overwrite or delete legacy tags `v1.0.0`–`v1.1.2`).
- **Structure**: Root holds project-level governance essentials only; contributor work lives under `contributors/<github-account>/`.

## 2. Five Mandatory Invariants
1. **Branch & Workspace Boundaries**:
   - Never push directly to `main`; commit on the contributor's personal branch and open a PR.
   - Edit skills, scripts, and detailed docs only inside the active contributor's `contributors/<account>/` directory. Never modify another contributor's folder without explicit instruction.
   - **Root allowlist**: Never add files or folders to repository root outside `README.md`, `README_zh.md`, `CHANGELOG.md`, `MAINTAINING.md`, `VERSION`, `AGENTS.md`, `CLAUDE.md`, `LICENSE`, `NOTICE.md`, `.gitignore`, `.gitattributes`, `.github/`, and `contributors/`.
2. **Progressive Disclosure (Humans + AI)**:
   - **L0 (Root Hub)**: Keep `README.md`, `README_zh.md`, and `AGENTS.md` concise and scannable; keep EN/ZH root READMEs synced.
   - **L1 (Index / Router)**: Keep `CHANGELOG.md` bullets to 1–2 concise lines and `SKILL.md` entry files lightweight with on-demand links.
   - **L2 (On-Demand Details)**: Place long analyses, architecture diagrams, regression reports, and reference modules inside `contributors/<account>/` or `references/` and link to them.
3. **Unified Version & Versioned-File Naming Rule**:
   - `VERSION` single-line format: `(0|1).MINOR.PATCH-<brief-slug>` (regex: `^(0|1)\.\d+\.\d+-(minor-patch|[a-z0-9]+(?:-[a-z0-9]+){0,3})$`).
   - **Tiny fixes** (typos, single link, micro formatting): always use `-minor-patch` (e.g., `0.1.1-minor-patch`, `1.0.1-minor-patch`).
   - **All other versions**: always append a 1–4 word lowercase kebab-case summary of what changed (e.g., `0.1.0-workspace-isolation`, `1.0.0-unified-release`).
   - **Bump rule**: Increment `MINOR` (reset `PATCH` to `0`) for milestones/refactors/new modules; increment `PATCH` for incremental updates within a milestone. Routine PRs log under `## Unreleased` without bumping `VERSION` unless explicitly cutting a version (avoids multi-PR version collisions).
   - **Unified naming across artifacts**: Reuse `v<VERSION>` everywhere — Git Tag `v<VERSION>`, release archive `GEMScript-v<VERSION>.zip`, and any standalone version note `v<VERSION>.md`.
4. **Unified Description & Changelog Format**:
   - **Changelog bullet** (under `## Unreleased` or `## v<VERSION> · YYYY-MM-DD — <1-line summary>`):
     `- **[Scope/Module]** <1-sentence verb-first summary of what changed & why> ([detail link if any])`
   - **Commit message**: `<type>(v<VERSION>): <concise summary>` (types: `feat`, `fix`, `refactor`, `docs`, `chore`).
   - **PR description**: State (1) Target scope (`contributors/<account>/` or root), (2) Concise summary matching `CHANGELOG.md`, (3) Linked L2 details (if any), and (4) Verification/redaction status.
   - Never expand historical `v1.0.0–v1.1.2` details back into root `CHANGELOG.md`.
5. **Confidentiality & Integrity Gate**:
   - Never commit unpublished research data, sample codes, raw `.opju`/`.docx`/`.pdf`/`.xlsx` files, credentials, or concrete local paths (`C:\Users\<name>\`, `/Users/<name>/`).
   - Keep valid YAML frontmatter (`name:` and `description:`) on every `SKILL.md` and zero broken relative Markdown links.

## 3. On-Demand Reading Route (Load Only What You Need)
- Working in `contributors/BadGuy-hang/` → read [contributors/BadGuy-hang/README_zh.md](contributors/BadGuy-hang/README_zh.md) (and run `python -X utf8 contributors/BadGuy-hang/export_guide.py` after editing `ge-lab-writing/`).
- Working in `contributors/xliu103/` → read [contributors/xliu103/HANDOVER.md](contributors/xliu103/HANDOVER.md).
- Changing release/versioning/governance rules → read [MAINTAINING.md](MAINTAINING.md).

## 4. Pre-Commit Self-Check
1. Verify current branch is not `main` and `git status` contains only intended files.
2. Verify root allowlist, `VERSION` ↔ `CHANGELOG.md` sync, version/description format, `SKILL.md` frontmatter, relative links, and zero local path leaks (enforced on PR by [.github/workflows/repo-check.yml](.github/workflows/repo-check.yml)).

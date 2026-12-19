# GEMScript · AI Agent Collaboration Charter (`AGENTS.md`)

> Read this file first before making any edit. Keep changes minimal, scoped, and aligned with **Progressive Disclosure** for both humans and AI agents.

## 1. Repository State & Architecture
- **Stage**: Development Edition (`v0.x.y-*`). Official releases will start at `v1.0.0-<brief-slug>` (do **not** overwrite or delete legacy tags `v1.0.0`–`v1.1.2`).
- **Structure**: Root holds project-level governance essentials only; contributor work lives under `contributors/<github-account>/`.

## 2. Five Mandatory Invariants
1. **Branch & Workspace Boundaries**:
   - Never push directly to `main`; always commit on the contributor's personal branch and open a PR.
   - Edit skills, scripts, and detailed docs only inside the active contributor's `contributors/<account>/` directory. Never modify another contributor's folder without explicit instruction.
   - **Root allowlist**: Never add new files or folders to repository root outside `README.md`, `README_zh.md`, `CHANGELOG.md`, `MAINTAINING.md`, `VERSION`, `AGENTS.md`, `CLAUDE.md`, `LICENSE`, `NOTICE.md`, `.gitignore`, `.gitattributes`, `.github/`, and `contributors/`.
2. **Progressive Disclosure (Humans + AI)**:
   - **L0 (Root Hub)**: Keep `README.md`, `README_zh.md`, and `AGENTS.md` concise and scannable; keep EN/ZH root READMEs synced.
   - **L1 (Index / Router)**: Keep `CHANGELOG.md` entries to 1–2 concise lines per change and `SKILL.md` entry files lightweight with on-demand links.
   - **L2 (On-Demand Details)**: Place long analyses, architecture diagrams, reports, and reference rules inside `contributors/<account>/` or `references/` and link to them.
3. **Auto-Versioning Naming Rule**:
   - Format in `VERSION`: `(0|1).MINOR.PATCH-<brief-slug>` (Git tag adds `v` prefix; release/version files reuse the same name).
   - **Tiny fixes** (typos, single link, micro formatting): always suffix `-minor-patch` (e.g., `0.1.1-minor-patch`, `1.0.1-minor-patch`).
   - **All other versions**: always append a 1–4 word lowercase kebab-case summary describing what changed (e.g., `0.1.0-workspace-isolation`, `1.0.0-unified-release`).
   - Match CI regex: `^(0|1)\.\d+\.\d+-(minor-patch|[a-z0-9]+(?:-[a-z0-9]+){0,3})$`.
4. **Changelog Discipline**:
   - For routine PRs, append only 1–2 concise bullets under `## Unreleased` in root `CHANGELOG.md` (linking deeper docs in `contributors/` if needed).
   - When cutting or bumping a version, update `VERSION` and promote `Unreleased` to `## v<VERSION> · YYYY-MM-DD — <1-line summary>`. Never expand historical `v1.0.0–v1.1.2` details back into root `CHANGELOG.md`.
5. **Confidentiality & Integrity Gate**:
   - Never commit unpublished research data, sample codes, raw `.opju`/`.docx`/`.pdf`/`.xlsx` files, credentials, or concrete local paths (`C:\Users\<name>\`, `/Users/<name>/`).
   - Keep valid YAML frontmatter (`name:` and `description:`) on every `SKILL.md` and zero broken relative Markdown links.

## 3. On-Demand Reading Route (Load Only What You Need)
- Working in `contributors/BadGuy-hang/` → read [contributors/BadGuy-hang/README_zh.md](contributors/BadGuy-hang/README_zh.md) (and run `python -X utf8 contributors/BadGuy-hang/export_guide.py` after editing `ge-lab-writing/`).
- Working in `contributors/xliu103/` → read [contributors/xliu103/HANDOVER.md](contributors/xliu103/HANDOVER.md).
- Changing release/versioning/governance rules → read [MAINTAINING.md](MAINTAINING.md).

## 4. Pre-Commit Self-Check
1. Verify current branch is not `main` and `git status` contains only intended files.
2. Verify root allowlist, `VERSION` ↔ `CHANGELOG.md` sync, `SKILL.md` frontmatter, relative links, and zero local path leaks (enforced on PR by [.github/workflows/repo-check.yml](.github/workflows/repo-check.yml)).

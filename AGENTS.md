# GEMScript · AI Agent Charter (`AGENTS.md`)

> **L0 Progressive-Disclosure Entry (~500 tokens)**: Read this first; load L2 docs below only for the area you touch. Every AI tool (Antigravity / Codex / Claude Code / Trae / Cursor / Copilot) must obey identical naming, description, and layering rules. This file overrides any conflicting legacy note inside `contributors/`.

## State
- **Stage**: Dev Edition (`0.x.y-*`). Official releases start at `1.0.0-<brief-slug>` (never touch legacy tags `v1.0.0`–`v1.1.2`).
- **Layout**: Root holds governance essentials only; contributor work lives in `contributors/<github-account>/`.

## 5 Mandatory Rules
1. **Branch & Scope**: Never push to `main`; use personal branch + PR. Edit only the active contributor's `contributors/<account>/`. Never add unlisted root files/dirs (allowlist: `README.md`, `README_en.md`, `CHANGELOG.md`, `MAINTAINING.md`, `VERSION`, `AGENTS.md`, `CLAUDE.md`, `LICENSE`, `NOTICE.md`, `.gitignore`, `.gitattributes`, `.github/`, `contributors/`).
2. **Progressive Disclosure (Humans + AI)**: Keep root docs short & collapsible (`README.md` default ZH + `README_en.md` EN synced, `CHANGELOG.md` 1-line summaries + `<details>`), push heavy details to subfolder workspace docs/references, and keep `SKILL.md` entries lightweight.
3. **Unified Version & Artifact Naming**: `VERSION` matches `^(0|1)\.\d+\.\d+-(minor-patch|[a-z0-9]+(?:-[a-z0-9]+){0,3})$` — tiny fixes always use `-minor-patch`; all other versions append a 1–4 word kebab-case summary (e.g., `0.1.0-workspace-isolation`, `1.0.0-unified-release`). Reuse `v<VERSION>` for Git Tags, `GEMScript-v<VERSION>.zip`, and `v<VERSION>.md`. Routine PRs log in `CHANGELOG.md` `## Unreleased` without bumping `VERSION`.
4. **Unified Descriptions**:
   - Changelog: `- **[Scope/Module]** <1-sentence verb summary> ([detail link])` (never expand legacy `v1.0.0–v1.1.2` inline).
   - Commit: `<type>(v<VERSION>): <concise summary>` (`feat|fix|refactor|docs|chore`).
   - PR: Scope + concise summary + L2 link (if any) + redaction/self-check status.
5. **Confidentiality & CI Gate**: Zero unpublished data/binaries (`.opju/.docx/.pdf/.xlsx`), zero concrete local paths (`C:\Users\<name>\`), valid `SKILL.md` YAML frontmatter (`name:` + `description:`), zero broken relative links (enforced by [.github/workflows/repo-check.yml](.github/workflows/repo-check.yml)).

## On-Demand L2 Reading Routes
- `contributors/BadGuy-hang/` → [contributors/BadGuy-hang/README_zh.md](contributors/BadGuy-hang/README_zh.md) (run `python -X utf8 contributors/BadGuy-hang/export_guide.py` after editing `ge-lab-writing/`).
- `contributors/xliu103/` → [contributors/xliu103/HANDOVER.md](contributors/xliu103/HANDOVER.md).
- Release / versioning / governance details → [MAINTAINING.md](MAINTAINING.md).

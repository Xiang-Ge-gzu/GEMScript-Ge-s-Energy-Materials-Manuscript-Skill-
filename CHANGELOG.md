# 更新记录 · Changelog

> 本文件遵循**渐进式披露原则**：仅保留面向快速 Review 的精简版本索引；各版本的架构细则、回归分析与历史全文均通过下方链接按需查阅。版本号规则与 Review 步骤见 [README_zh.md](README_zh.md#31-ai-自动生成版本编号规范) 与 [MAINTAINING.md](MAINTAINING.md)。

## Unreleased

- _待归入下一开发版迭代的改动将由协作者 / AI 按 1–2 行摘要登记在此。_

## v0.1.0-workspace-isolation · 2026-12-19 — 贡献者目录隔离与开发版治理基线

- **目录隔离**：建立 `contributors/BadGuy-hang/` 与 `contributors/xliu103/` 独立工作区，根目录仅保留项目级治理必需品，为后续官方 `skills/` 收敛预留空间。
- **历史去重**：清理 PR #1 遗留的 8 个完全重复及误拼接文件（含两处 `xliu` 与 `training/` 内冗余副本），为两位协作者补齐独立双语 README。
- **开发版渐进式文档**：重构根目录 `README.md` / `README_zh.md` 为开发版治理门户，并将 `CHANGELOG.md` 重构为渐进式版本索引。
- **跨 AI 规范与自动校验**：新增根目录 [AGENTS.md](AGENTS.md)、[CLAUDE.md](CLAUDE.md)、[.github/CODEOWNERS](.github/CODEOWNERS) 及 [GitHub Actions PR 校验](.github/workflows/repo-check.yml)，确立 `v0.x.y-<brief-slug>` / `minor-patch` → `v1.x.y-<brief-slug>` 版本体系。
- **防误传护栏**：将 [.gitignore](.gitignore) 从严苛白名单改为科研安全黑名单，并新增 [.gitattributes](.gitattributes) 统一 LF 换行。

---

## 历史版本归档（v1.0.0 – v1.1.2 · 重组前单线阶段）

> 以下为目录重构前已公开发布的历史版本（原 Tag 永久保留不覆写）。开发版期间此处仅保留索引，详细说明请点击对应链接按需查阅：

| 版本 | 日期 | 简要说明 | 详版日志与发布链接 |
| :--- | :--- | :--- | :--- |
| **v1.1.2** | 2026-12-17 | `ge-lab-writing` 分层按需加载架构与终稿科研主张冻结 | [详版归档](contributors/BadGuy-hang/CHANGELOG_v1.md#112--2026-12-17) · [回归报告](contributors/BadGuy-hang/GEMScript-Report-v1.1.2.md) · [GitHub Release](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/tag/v1.1.2) |
| **v1.1.1** | 2026-12-17 | 发布首轮强化校准语料（7 段 / 65 修订）并强化试剂与条件核查 | [详版归档](contributors/BadGuy-hang/CHANGELOG_v1.md#111--2026-12-17) · [首轮语料](contributors/BadGuy-hang/training/calibration/round-01/) · [GitHub Release](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/tag/v1.1.1) |
| **v1.1.0** | 2026-12-16 | 首次公开 39 篇清洗语料、SI 节选、复核脚本与 MIT / CC BY 4.0 授权边界 | [详版归档](contributors/BadGuy-hang/CHANGELOG_v1.md#110) · [训练目录](contributors/BadGuy-hang/training/) · [GitHub Release](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/tag/v1.1.0) |
| **v1.0.0** | 2026-12-16 | 首次发布可独立使用的能源材料写作 Skill 与跨平台单文件指南 | [详版归档](contributors/BadGuy-hang/CHANGELOG_v1.md#100) · [GitHub Release](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/tag/v1.0.0) |

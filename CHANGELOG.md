# 更新记录 · Changelog

> **渐进式披露索引**：默认仅展示各版本的一句话结论，需要核对明细时再点击折叠块或跳转详版链接。规则见 [README.md](README.md) · [MAINTAINING.md](MAINTAINING.md)。

## Unreleased

- _常规 PR 请在此按 `- **[模块/目录]** <动词开头的一句话说明>（[详版链接]）` 登记 1–2 行摘要。_

## v0.1.0-workspace-isolation · 2026-12-19 — 贡献者目录隔离与开发版渐进式治理基线

> 将 `BadGuy-hang` 与 `xliu103` 的成果隔离至 `contributors/`，清理 8 处历史重复/误传文件，落地人机双端渐进式根目录门户、跨 AI 规范与 PR 自动校验。

<details>
<summary>展开本版 5 项改动明细</summary>

- **[目录结构]** 建立 `contributors/BadGuy-hang/` 与 `contributors/xliu103/` 独立工作区，根目录仅保留项目级必需品，为后续官方 `skills/` 收敛预留干净顶层。
- **[历史去重]** 清理 PR #1 遗留的 8 个重复及误拼接文件（两处 `xliu` 与 `training/` 内冗余副本），为两位协作者恢复独立双语 README。
- **[渐进式文档]** 将根目录 `README.md`（默认中文）、`README_en.md`（英文）、`CHANGELOG.md`、`MAINTAINING.md` 全面重构为可折叠的渐进式披露门户（含开发版规则与正式版功能双路线图），并将历史 v1.x 详版日志无损下沉至 [CHANGELOG_v1.md](contributors/BadGuy-hang/CHANGELOG_v1.md)。
- **[跨 AI 治理]** 新增轻量化 [AGENTS.md](AGENTS.md)、[CLAUDE.md](CLAUDE.md)、[.github/CODEOWNERS](.github/CODEOWNERS) 及 [GitHub Actions PR 校验](.github/workflows/repo-check.yml)，确立 `v0/v1.x.y-<brief-slug>` / `-minor-patch` 统一版本与说明规范。
- **[防误传护栏]** 将 [.gitignore](.gitignore) 升级为科研安全黑名单模式，新增 [.gitattributes](.gitattributes) 统一 LF 换行。

</details>

---

<details>
<summary><b>历史版本归档索引（v1.0.0 – v1.1.2 · 重组前单线阶段，点击展开跳转链接）</b></summary>

> 以下历史 Tag 永久保留不覆写；开发版期间此处不展开详文，请按需点击右侧链接查阅：

| 版本 | 日期 | 一句话摘要 | 详版归档与发布链接 |
| :--- | :--- | :--- | :--- |
| **v1.1.2** | 2026-12-17 | `ge-lab-writing` 分层按需加载架构与终稿科研主张冻结 | [详版归档](contributors/BadGuy-hang/CHANGELOG_v1.md#112--2026-12-17) · [回归报告](contributors/BadGuy-hang/GEMScript-Report-v1.1.2.md) · [Release](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/tag/v1.1.2) |
| **v1.1.1** | 2026-12-17 | 首轮强化校准语料（7 段 / 65 修订）与试剂条件核查 | [详版归档](contributors/BadGuy-hang/CHANGELOG_v1.md#111--2026-12-17) · [首轮语料](contributors/BadGuy-hang/training/calibration/round-01/) · [Release](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/tag/v1.1.1) |
| **v1.1.0** | 2026-12-16 | 首次公开 39 篇清洗语料、SI 节选、复核脚本与 MIT/CC BY 4.0 边界 | [详版归档](contributors/BadGuy-hang/CHANGELOG_v1.md#110) · [训练目录](contributors/BadGuy-hang/training/) · [Release](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/tag/v1.1.0) |
| **v1.0.0** | 2026-12-16 | 首个独立能源材料写作 Skill 与跨平台单文件指南 | [详版归档](contributors/BadGuy-hang/CHANGELOG_v1.md#100) · [Release](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/tag/v1.0.0) |

</details>

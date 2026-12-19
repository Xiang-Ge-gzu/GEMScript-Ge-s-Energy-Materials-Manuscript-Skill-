# GEMScript · 开发版（Development Edition）

[![Stage](https://img.shields.io/badge/Stage-Development%20Edition-d97706.svg)](#1-制作目标与演进路线)
[![Version](https://img.shields.io/badge/Version-v0.1.0--workspace--isolation-2563eb.svg)](CHANGELOG.md)
[![AI Governance](https://img.shields.io/badge/AI%20Governance-AGENTS.md%20%2B%20GitHub%20Actions-0f766e.svg)](#3-内置-ai-规范自动版本编号与改动日志机制)
[![Architecture](https://img.shields.io/badge/Architecture-Progressive%20Disclosure-7c3aed.svg)](#1-制作目标与演进路线)
[![License](https://img.shields.io/badge/License-MIT%20%2B%20CC%20BY%204.0-16a34a.svg)](NOTICE.md)

[English](README.md) · **简体中文** · [改动日志](CHANGELOG.md) · [维护与发版手册](MAINTAINING.md) · [AI 协作宪章](AGENTS.md)

> [!IMPORTANT]
> **当前仓库处于重构开发版阶段（`v0.x.y-*`）。**  
> - **查找原版本（v1.x）功能与使用说明**：本首页暂不展开具体技能教程，原有论文写作、逻辑自查、Origin 绘图与语料复核说明已完整归档在各贡献者目录的独立 README 中（见下表）。  
> - **首页切换约定**：待开发版收敛定型并发布正式版（`v1.0.0-<brief-slug>`）后，本 `README_zh.md` 与 `README.md` 将自动切换回面向最终用户的**产品功能介绍与快速上手门户**，开发规范下沉至 [MAINTAINING.md](MAINTAINING.md)。

---

## 快速入口：原有功能与贡献者工作区

| 工作区 | 负责协作者 | 包含的原有技能与资料 | 功能与使用文档入口 |
| :--- | :--- | :--- | :--- |
| **`contributors/BadGuy-hang/`** | [@BadGuy-hang](https://github.com/BadGuy-hang) | `ge-lab-writing`（v1.1.2 按需加载课题组写作技能）、跨平台单文件指南、39 篇论文清洗语料与复核脚本 | [中文说明](contributors/BadGuy-hang/README_zh.md) · [English](contributors/BadGuy-hang/README.md) · [项目导航](contributors/BadGuy-hang/项目导航.md) · [v1.x 详版日志](contributors/BadGuy-hang/CHANGELOG_v1.md) |
| **`contributors/xliu103/`** | [@xliu103](https://github.com/xliu103) | `energy-materials-paper-writing`、`逻辑自查`、`origin-scientific-plotting`（基于 5 篇代表作提炼的三联技能套组） | [中文说明](contributors/xliu103/README_zh.md) · [English](contributors/xliu103/README.md) · [交接手册](contributors/xliu103/HANDOVER.md) |

> 历史公开安装包（v1.1.0 – v1.1.2）仍可通过 [GitHub Releases](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases) 下载，不受本次重构影响。

---

## 1. 制作目标与演进路线

**GEMScript**（*Ge's Energy & Materials Manuscript Skill*，贵州大学葛翔教授课题组）的终局目标，是交付一套**长期可维护、双端兼顾、且对人类与 AI Agent 均遵循渐进式披露架构（Progressive Disclosure Architecture）**的能源材料科研写作技能库：

- **交付形态双端兼顾**：以本地 AI 编程助手的目录式 `SKILL.md`（适配 Antigravity / Claude Code / Codex / Trae / Cursor）为主入口，同时提供自动化导出的单文件 Markdown 指南，兼容 ChatGPT / Gemini / DeepSeek 等网页对话平台。
- **人机双端渐进式披露架构**：
  ```mermaid
  flowchart LR
      L0["L0 · 顶层门户<br/>README / AGENTS.md<br/>30 秒读懂定位与规则"] --> L1["L1 · 索引与路由层<br/>CHANGELOG / SKILL.md 入口<br/>按任务精准跳转，控上下文开销"]
      L1 --> L2["L2 · 按需详版层<br/>references/ / 工作区文档 / 版本报告<br/>仅在需要时深入读取"]
  ```
  - **对人类**：首页和改动日志永远精炼可扫读，长篇技术细节、回归分析与历史记录全部下沉并挂载链接。
  - **对 AI Agent**：单技能入口保持轻量、按需路由加载参考模块，避免一次塞入冗余上下文导致注意力稀释或 Token 浪费。

### 阶段演进路线

| 里程碑 | 示例版本名 | 核心目标 |
| :--- | :--- | :--- |
| **Phase 1（当前）** | `v0.1.0-workspace-isolation` | 按协作者隔离 `contributors/` 工作区、清理历史冗余、建立开发版治理门户、AI 守规体系与 PR 自动校验 |
| **Phase 2** | `v0.2.0-<slug>` | 用真实课题组论文实测对比两套写作技能，明确技能职责边界并收敛出统一官方 `skills/` 草案 |
| **Phase 3** | `v0.3.0-<slug>` | 将大体积论文全文语料与一次性本机抓取脚本从公开主仓解耦，统一跨平台自动化导出流水线 |
| **正式发布** | `v1.0.0-<brief-slug>` | 启用统一官方 `skills/` 与自动导出指南；根目录 `README` 切换为正式产品功能介绍（通过后缀自然避开历史 `v1.0.0–v1.1.2` Tag） |

---

## 2. 协作者制作规范

### 2.1 Git 分支与 PR 协作流程

为了保证主分支 `main` 随时处于可审核、可演进的健康状态，所有协作者（含使用 AI 辅助提交）统一遵循以下流程：

1. **各用各的分支（严禁直推 `main`）**：主分支受保护。每人固定在自己的分支上开发（例如 `Ge-Xiang-branch`、`dev-姓名拼音`），AI 改完代码也只提交到自己的分支。
2. **开工前先同步 `main`**：每次启动新改动前，先把最新 `main` 合并回个人分支，避免基于旧结构产生大面积冲突。
3. **改完提 Pull Request（PR）**：在 GitHub 发起 `个人分支 → main` 的 PR，标题写清本次核心改动，等待 GitHub Actions 自动校验变绿并经导师审阅合并。
4. **遇冲突先看分支标记**：出现 `<<<<<<<` / `>>>>>>>` 时先核对 `Current` 与 `Incoming` 对应分支；拿不准时群里截图确认，**务必清除全部冲突标记后再提交**。
5. **守好各自责任区（宽松协同）**：日常技能、脚本与详细文档只修改自己的 `contributors/<账号>/` 目录；允许在个人 PR 中顺带更新根目录 `CHANGELOG.md` 或 `README`（须保持精简），由 `.github/CODEOWNERS` 自动通知导师审阅把关；**严禁私自改动他人目录**。

### 2.2 根目录文件准入规则

开发版期间，根目录仅允许存放以下**项目级必需品**（由 GitHub Actions 自动强制校验，禁止向根目录堆放个人技能、测试脚本或原始资料）：

| 允许路径 | 类型 | 职责与变更规则 |
| :--- | :--- | :--- |
| `README.md` / `README_zh.md` | 门户文档 | 开发版双语总览与规范；保持 L0 精简，中英文同步更新 |
| `CHANGELOG.md` | 索引文档 | 渐进式披露版本索引；只记 1–2 行精炼摘要与详版跳转链接 |
| `MAINTAINING.md` | 治理详版 | 版本规范、发布步骤、渐进式披露细则与正式版切换清单 |
| `VERSION` | 元数据 | 当前唯一版本号（单行文本，须通过版本正则校验） |
| `AGENTS.md` / `CLAUDE.md` | AI 规范 | 跨 AI 编码助手统一入口宪章（`< 1,000 Tokens`）及 Claude Code 薄指针 |
| `LICENSE` / `NOTICE.md` | 法务授权 | 项目统一 MIT（自有代码）与 CC BY 4.0（自有文档）授权边界说明 |
| `.gitignore` / `.gitattributes` | 仓库护栏 | 科研安全黑名单（防未发表数据/Origin/Office 误传）与跨平台 LF 换行 |
| `.github/` | 自动治理 | `CODEOWNERS` 责任区路由与 `workflows/repo-check.yml` 自动 PR 校验 |
| `contributors/` | 协作者区 | 仅包含 `BadGuy-hang/`、`xliu103/`（及未来新增协作者）独立子目录 |

### 2.3 科研保密与内容红线

- **零未发表数据泄露**：严禁提交未发表实验数据、样品代号、`.opju`/`.docx`/`.pdf`/`.xlsx` 原件、个人邮箱/密钥或本机绝对路径（如 `C:\Users\<username>\`）。
- **零死链与合法技能头**：每个 `SKILL.md` 必须保留包含 `name:` 与 `description:` 的 YAML Frontmatter；所有 Markdown 相对路径链接必须真实有效。

---

## 3. 内置 AI 规范、自动版本编号与改动日志机制

本开发版内置**“跨 AI 软约束 + GitHub Actions 硬校验”**双保险，确保不同协作者使用任意 AI 工具更新仓库时都遵循完全一致的标准：

- **自动加载的 AI 宪章**：根目录 [AGENTS.md](AGENTS.md) 会被 Antigravity、Codex、Trae、Cursor 等工具自动读取，[CLAUDE.md](CLAUDE.md) 同步引导 Claude Code 读取同一份规范，避免“每个人的 AI 各写各的风格”。
- **GitHub Actions 自动 PR 校验**：每次发起指向 `main` 的 PR，[repo-check.yml](.github/workflows/repo-check.yml) 会自动执行 6 项检查——根目录准入白名单、科研敏感文件拦截、`VERSION` 格式正则、`SKILL.md` YAML 头、全库相对链接零死链、以及本机路径泄露扫描。

### 3.1 AI 自动生成版本编号规范

所有由 AI 或人工生成的版本号、Git Tag、发版包文件名及版本详版文件名，统一遵循以下命名规范（`VERSION` 不带 `v`，Git Tag 与显示标题带 `v` 前缀）：

| 阶段 | 改动级别 | 命名格式 | 示例 | 说明 |
| :--- | :--- | :--- | :--- | :--- |
| **开发版** | **实质改动 / 里程碑 / 重构** | `v0.MINOR.PATCH-<brief-slug>` | `v0.1.0-workspace-isolation`<br>`v0.2.0-skill-convergence` | AI 必须根据本次核心变更自动生成 1–4 个英文小写短词（kebab-case）作为简要说明 |
| **开发版** | **极小修补**（错别字、单行链接、格式微调） | `v0.MINOR.PATCH-minor-patch` | `v0.1.1-minor-patch` | 极小改动统一使用固定后缀 `minor-patch`，不再编造冗长说明 |
| **正式版** | **正式发布与功能迭代** | `v1.MINOR.PATCH-<brief-slug>` | `v1.0.0-unified-release`<br>`v1.1.0-eis-plotting` | 以 `1.0.0` 为正式起点，后缀既直观说明版本重点，又 100% 规避历史遗留的 `v1.0.0–v1.1.2` 旧 Tag 冲突 |
| **正式版** | **极小修补** | `v1.MINOR.PATCH-minor-patch` | `v1.0.1-minor-patch` | 正式版内的极小修补统一命名为 `minor-patch` |

- **递增约定**：`MINOR` 随阶段里程碑或新增模块 `+1`（同时归零 `PATCH`）；`PATCH` 随同一里程碑内合并的增量改动 `+1`；同一套编号同步用于 `VERSION`、Git Tag、Release 附件（如 `GEMScript-v0.1.0-workspace-isolation.zip`）与可选的版本详版文件名。

### 3.2 AI 统一说明规范与改动日志方法（渐进式披露）

所有协作者的 AI 在提交代码、发起 PR、生成版本说明文件和更新日志时，均按 [AGENTS.md](AGENTS.md) 遵循统一格式（避免风格割裂与多人并行改 `VERSION` 冲突）：

1. **版本文件名统一复用 `v<VERSION>`**：Git Tag（`v<VERSION>`）、发版压缩包（`GEMScript-v<VERSION>.zip`）与独立版本报告（`v<VERSION>.md`）均与 `VERSION` 保持完全一致，非极小改动一律带 `<brief-slug>` 说明。
2. **统一改动日志条目格式**：常规 PR 仅在根目录 [CHANGELOG.md](CHANGELOG.md) 的 `## Unreleased` 下追加 **1–2 行**精简条目（不擅自升 `VERSION`，防止多人并行 PR 抢号冲突）：
   `- **[模块/目录]** <动词开头的一句话核心改动说明>（[详版文档链接（如有）]）`
3. **统一 Commit 与 PR 说明规范**：
   - **Commit 标题**：`<type>(v<VERSION>): <简明改动说明>`（`type` 取 `feat` / `fix` / `refactor` / `docs` / `chore`）；
   - **PR 描述**：按统一 4 点输出——① 改动范围（涉及的 `contributors/<账号>/` 或根文件）、② 与 `CHANGELOG.md` 对齐的简明摘要、③ 下沉详版链接（如有）、④ 脱敏与自检确认。
4. **版本落盘 / 里程碑合入时**：由 AI 协助将 `Unreleased` 归档为 `## v<VERSION> · YYYY-MM-DD — <一句话中文/双语概述>` 并同步更新 `VERSION`；长篇技术说明下沉至对应工作区挂载链接，历史旧版本（`v1.0.0 – v1.1.2`）始终仅留索引链接。

---

## 4. 如何 Review 改动日志与 PR

导师或协作者在审核 PR 时，推荐按以下 **3 步渐进式 Review 流程**快速把关（通常 1–2 分钟即可完成）：

1. **L0 查机器护栏**：先看 GitHub PR 页面的 **Repo Governance Check** 是否全部绿灯（已自动帮你排除了根目录乱放文件、未发表原件、死链、`VERSION` 格式错误和本地路径泄露）。
2. **L1 扫读改动日志（[CHANGELOG.md](CHANGELOG.md)）**：
   - 核对版本后缀（`<brief-slug>` 或 `minor-patch`）是否与本次实际改动量级匹配；
   - 核对条目是否言简意赅（1–2 行/条），未把长篇过程分析堆进根目录；
   - 若修改了 `VERSION`，确认其与 `CHANGELOG.md` 顶部条目完全一致。
3. **L2 按需下钻业务细节**：仅点击 PR 改动涉及的 `contributors/<账号>/` 下具体 `SKILL.md`、脚本或下沉详版链接，核查科学逻辑、脱敏合规性与实际可用性；确认无误后批准合并。

---

## 5. 开源协议与维护

- 详细维护与正式版切换操作见 [MAINTAINING.md](MAINTAINING.md)；完整版本索引见 [CHANGELOG.md](CHANGELOG.md)。
- 项目自有代码采用 [MIT License](LICENSE)，自有文档采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，第三方材料授权边界见 [NOTICE.md](NOTICE.md)。

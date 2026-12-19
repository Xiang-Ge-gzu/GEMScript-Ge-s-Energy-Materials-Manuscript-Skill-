# GEMScript · 开发版（Development Edition）

[![阶段](https://img.shields.io/badge/阶段-开发版%20Dev-d97706.svg)](VERSION)
[![版本](https://img.shields.io/badge/版本-v0.1.0--workspace--isolation-2563eb.svg)](CHANGELOG.md)
[![AI 规范](https://img.shields.io/badge/AI%20规范-AGENTS.md%20%2B%20自动校验-0f766e.svg)](AGENTS.md)
[![架构](https://img.shields.io/badge/架构-渐进式披露-7c3aed.svg)](MAINTAINING.md)
[![协议](https://img.shields.io/badge/协议-MIT%20%2B%20CC%20BY%204.0-16a34a.svg)](NOTICE.md)

**简体中文** · [English](README_en.md) · [改动日志](CHANGELOG.md) · [AI 宪章](AGENTS.md) · [维护手册](MAINTAINING.md)

> [!TIP]
> **新手协作者先看 · 为什么首页这么短？（渐进式披露架构）**  
> 本仓库所有消耗人或 AI 注意力的核心文件（`README`、`CHANGELOG`、`AGENTS.md`、`VERSION`、`MAINTAINING.md`）都按 **“首页先看结论与路线图 → 需要细则再点开折叠 → 干活时再点进对应子文件”** 设计，既让你 30 秒看懂全局，也帮 AI 省下上下文，避免信息过载。
>
> **当前为开发版（`v0.1.0-workspace-isolation`）**：原 v1.x 功能与使用说明请直接进入下方贡献者目录查看；待开发收敛并发布正式版（`v1.0.0-<brief-slug>`）后，本首页将切换回面向最终用户的**产品功能介绍**。

## 快速导航（按需求直达）

| 我想做什么 | 直达入口 |
| :--- | :--- |
| **查看原版 v1.x 功能与技能** | `contributors/BadGuy-hang/`（[中文](contributors/BadGuy-hang/README_zh.md) · [EN](contributors/BadGuy-hang/README.md)） · `contributors/xliu103/`（[中文](contributors/xliu103/README_zh.md) · [EN](contributors/xliu103/README.md)） · [历史 Releases](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases) |
| **看当前版本与改动索引** | [CHANGELOG.md](CHANGELOG.md) · 当前版本 [VERSION](VERSION)（一行内自带 `阶段.里程碑.修补-一句话说明`） |
| **了解 AI 自动守规与校验** | [AGENTS.md](AGENTS.md)（AI 自动加载，仅 ~520 Tokens） · [CLAUDE.md](CLAUDE.md) · [PR 自动校验](.github/workflows/repo-check.yml) |
| **查阅完整维护与发版细则** | [MAINTAINING.md](MAINTAINING.md) · [.github/CODEOWNERS](.github/CODEOWNERS) · [LICENSE](LICENSE) / [NOTICE.md](NOTICE.md) |

### 路线图一：开发版规则与演进路线图

```mermaid
flowchart LR
    P1["v0.1 · 目录隔离与 AI 治理<br/>contributors/ · AGENTS.md · CI 护栏"] --> P2["v0.2 · 真稿实测与技能收敛<br/>对比两套写作流 · 确定官方 skills/"]
    P2 --> P3["v0.3 · 语料解耦与自动导出<br/>剥离大语料/旧脚本 · 统一单文件指南"]
    P3 --> GA["v1.0.0-xxx · 切换正式版<br/>README 转为功能门户 · 持续迭代"]
```

### 路线图二：正式版预期功能路线图（`v1.0.0+`）

```mermaid
flowchart LR
    D["原始数据 / .opju"] --> F1["科研绘图 Skill<br/>OriginPro 自动化出图与核验"]
    F1 --> F2["论文构思与写作 Skill<br/>顶刊框架 · 课题组风格润色 · 投稿信"]
    F2 --> F3["魔鬼审稿逻辑自查 Skill<br/>图文一致性 · 热力学与去 AI 腔"]
    F3 -- "发现图数不符" --> F1
    F3 -- "核验通过" --> OUT["双端交付<br/>本地 AI Skill + 网页单文件指南"]
```

---

## 按需展开（点击查看具体规范）

<details>
<summary><b>1. 制作目标与渐进式分层原则</b> — 双端交付 · 面向人与 AI 的三层信息组织</summary>

**GEMScript**（*Ge's Energy & Materials Manuscript Skill*，贵州大学葛翔教授课题组）的终局目标，是交付一套**长期可维护、双端兼顾、且各板块对人与 AI 都易读省心的能源材料科研写作技能库**：

- **交付形态双端兼顾**：以本地 AI 编程助手的目录式 `SKILL.md`（适配 Antigravity / Claude Code / Codex / Trae / Cursor）为主入口，同时自动导出单文件 Markdown 指南，兼容 ChatGPT / Gemini / DeepSeek 等网页对话平台。
- **全库三层渐进式组织**：
  1. **首页一屏总览**（`README.md`、`AGENTS.md`、`VERSION`）：先给结论、路线图与导航，不铺长文；
  2. **折叠与索引层**（`CHANGELOG.md`、各折叠块、`SKILL.md` 入口）：只列精简条目与按需路由；
  3. **具体子文件详版**（`contributors/*`、`references/*`、版本报告与维护手册）：需要改哪块、查哪块时再点进去看，平时不占用人或 AI 的注意力。

</details>

<details>
<summary><b>2. 协作者制作规范与根目录文件规则</b> — 分支 / PR 5 条流程 · 根目录白名单 · 保密红线</summary>

### 2.1 Git 协作 5 条流程
1. **各用各的分支（严禁直推 `main`）**：主分支受保护；每人固定在自己的分支开发（如 `Ge-Xiang-branch`、`dev-姓名拼音`），AI 改动同样只提交到个人分支。
2. **开工前先同步 `main`**：开始新改动前先把最新 `main` 合并回个人分支。
3. **改完提 Pull Request（PR）**：发起 `个人分支 → main` 的 PR，等待 GitHub Actions 变绿并经导师审阅合并。
4. **遇冲突先看分支标记**：核对 `<<<<<<<` / `>>>>>>>` 对应分支，不确定先群里确认，**删净冲突标记后再提交**。
5. **守好各自责任区（宽松协同）**：日常技能、脚本与详版文档只改自己的 `contributors/<账号>/`；允许在 PR 中顺带更新根目录 `CHANGELOG.md` / `README`（保持精简），由 `.github/CODEOWNERS` 自动通知导师审核；严禁私改他人目录。

### 2.2 根目录准入白名单（CI 自动校验）
根目录仅允许存放以下项目级必需品，禁止堆放个人技能、测试脚本或长篇过程文档：
- **核心文档**：`README.md`（默认中文）、`README_en.md`（英文）、`CHANGELOG.md`、`MAINTAINING.md`、`VERSION`
- **AI 与自动化**：`AGENTS.md`、`CLAUDE.md`、`.github/`（`CODEOWNERS` + `copilot-instructions.md` + `workflows/repo-check.yml`）
- **法务与护栏**：`LICENSE`、`NOTICE.md`、`.gitignore`、`.gitattributes`
- **协作者区**：`contributors/`（内含 `BadGuy-hang/`、`xliu103/` 等独立子目录）

### 2.3 科研保密与质量红线
- 严禁提交未发表数据、样品代号、`.opju`/`.docx`/`.pdf`/`.xlsx` 原件、密钥或本机绝对路径（`C:\Users\<username>\`）。
- 每个 `SKILL.md` 必须具备合法 YAML 头（`name:` 与 `description:`），所有相对链接必须零死链。

</details>

<details>
<summary><b>3. 内置 AI 规范、版本命名与统一说明方法</b> — <code>AGENTS.md</code> + GitHub Actions · <code>v0/v1.x.y-&lt;slug&gt;</code></summary>

本开发版内置**“自动加载的 [AGENTS.md](AGENTS.md)（+ [CLAUDE.md](CLAUDE.md) / [.github/copilot-instructions.md](.github/copilot-instructions.md)）+ GitHub Actions [自动 PR 校验](.github/workflows/repo-check.yml)”**双保险，保证任何协作者用任何 AI 工具更新时都遵循同一规范：

### 3.1 `VERSION` 的渐进式结构与命名规范
版本号本身自带 **“阶段位 → 里程碑.修补 → 一句话说明”**（`VERSION` 不带 `v`；Git Tag、发版压缩包 `GEMScript-v<VERSION>.zip` 与独立版本说明 `v<VERSION>.md` 统一带 `v` 前缀）：

| 阶段 | 改动级别 | 格式 | 示例 |
| :--- | :--- | :--- | :--- |
| **开发版** | 实质改动 / 重构 / 里程碑 | `v0.MINOR.PATCH-<brief-slug>` | `v0.1.0-workspace-isolation` |
| **开发版** | 极小修补（错别字/单行链接/微调） | `v0.MINOR.PATCH-minor-patch` | `v0.1.1-minor-patch` |
| **正式版** | 正式发布与功能迭代（避开旧 Tag） | `v1.MINOR.PATCH-<brief-slug>` | `v1.0.0-unified-release` |
| **正式版** | 极小修补 | `v1.MINOR.PATCH-minor-patch` | `v1.0.1-minor-patch` |

- 除极小修补固定命名为 `minor-patch` 外，AI 必须自动在版本号后附 1–4 词英文 kebab-case 简要说明；常规 PR 先登记在 `CHANGELOG.md` 的 `## Unreleased`，不擅自升 `VERSION` 以防多人冲突。

### 3.2 统一说明格式（AI 自动遵循）
- **改动日志条目**：`- **[模块/目录]** <动词开头的一句话核心改动说明>（[详版链接（如有）]）`（长篇细节放进各自目录挂载链接，历史 `v1.0.0–v1.1.2` 始终仅留链接索引）。
- **Commit 标题**：`<type>(v<VERSION>): <简明说明>`（`feat` / `fix` / `refactor` / `docs` / `chore`）。
- **PR 描述 4 要素**：① 改动范围 ② 与 `CHANGELOG.md` 一致的简明摘要 ③ 关联详版文档链接（如有） ④ 脱敏与校验状态。

</details>

<details>
<summary><b>4. 如何 1 分钟 Review 改动日志与 PR</b> — 3 步快速审阅清单</summary>

1. **先看自动安检**：确认 PR 页的 **Repo Governance Check** 绿灯通过（已自动核验根目录白名单、禁止文件、版本号格式、YAML 头、零死链、无本机路径泄露与首页精简长度）。
2. **再看改动摘要**：扫一眼 [CHANGELOG.md](CHANGELOG.md)，核对版本号后缀（`<brief-slug>` / `minor-patch`）是否贴切、条目是否精简（1–2 行），若改了 `VERSION` 确认与顶部标题一致。
3. **最后只看改到的具体文件**：只点开本次 PR 真正修改的那几个技能文件或关联详版文档，核查科研逻辑与脱敏合规性，确认无误即可合并（无需通读整个仓库）。

</details>

---

自有代码采用 [MIT](LICENSE)，自有文档采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，第三方授权边界见 [NOTICE.md](NOTICE.md)。

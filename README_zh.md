# GEMScript · 开发版（Development Edition）

[![Stage](https://img.shields.io/badge/Stage-Dev%20Edition-d97706.svg)](VERSION)
[![Version](https://img.shields.io/badge/Version-v0.1.0--workspace--isolation-2563eb.svg)](CHANGELOG.md)
[![AI Governance](https://img.shields.io/badge/AI%20Governance-AGENTS.md%20%2B%20CI-0f766e.svg)](AGENTS.md)
[![Architecture](https://img.shields.io/badge/Architecture-Progressive%20Disclosure-7c3aed.svg)](MAINTAINING.md)
[![License](https://img.shields.io/badge/License-MIT%20%2B%20CC%20BY%204.0-16a34a.svg)](NOTICE.md)

[English](README.md) · **简体中文** · [改动日志](CHANGELOG.md) · [AI 宪章](AGENTS.md) · [维护手册](MAINTAINING.md)

> [!TIP]
> **新手协作者必读 · 全库采用「渐进式披露架构」**  
> 本仓库所有消耗人或 AI 注意力的文件（`README`、`CHANGELOG`、`AGENTS.md`、`VERSION`、`MAINTAINING.md`）都按 **“先看一句话结论 → 需要时再点开折叠或点进子文档”** 设计，既让你 30 秒看懂全局，也避免 AI 一次读入过多噪音。
>
> **当前处于重构开发版（`v0.1.0-workspace-isolation`）**：原 v1.x 功能与使用教程请直接进入下方贡献者工作区查看；待开发收敛并发布正式版（`v1.0.0-<brief-slug>`）后，本首页将切换回面向最终用户的**产品功能介绍**。

## 快速导航（按需求直达）

| 我想做什么 | 直达入口 |
| :--- | :--- |
| **使用原版 v1.x 技能与语料** | `contributors/BadGuy-hang/`（[中文](contributors/BadGuy-hang/README_zh.md) · [EN](contributors/BadGuy-hang/README.md)） · `contributors/xliu103/`（[中文](contributors/xliu103/README_zh.md) · [EN](contributors/xliu103/README.md)） · [历史 Releases](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases) |
| **快速看版本与改动** | [CHANGELOG.md](CHANGELOG.md) · 当前版本 [VERSION](VERSION)（自带 `阶段.里程碑.修补-一句话说明` 三层信息） |
| **了解 AI 自动守规与校验** | [AGENTS.md](AGENTS.md)（自动加载 < 600 Tokens） · [CLAUDE.md](CLAUDE.md) · [PR 自动校验](.github/workflows/repo-check.yml) |
| **查阅完整维护与发版细则** | [MAINTAINING.md](MAINTAINING.md) · [.github/CODEOWNERS](.github/CODEOWNERS) · [LICENSE](LICENSE) / [NOTICE.md](NOTICE.md) |

---

## 按需展开（点击查看对应规范）

<details>
<summary><b>1. 制作目标与演进路线</b> — 双端交付 · 人机双端渐进式披露 · Phase 1 → v1.0.0</summary>

**GEMScript**（*Ge's Energy & Materials Manuscript Skill*，贵州大学葛翔教授课题组）的终局目标，是交付一套**长期可维护、双端兼顾、且各板块对人或 AI 均具备渐进式披露架构**的能源材料科研写作技能库：

- **双端兼顾**：以本地 AI 编程助手的目录式 `SKILL.md`（Antigravity / Claude Code / Codex / Trae / Cursor）为主，同时自动导出单文件 Markdown 指南兼容 ChatGPT / Gemini / DeepSeek 等网页端。
- **三层渐进式披露**：`L0 顶层一屏总览（README / AGENTS.md / VERSION）` → `L1 索引与折叠路由（CHANGELOG / SKILL.md 入口）` → `L2 按需详版（contributors/* / references/* / 版本报告）`。

| 阶段 | 版本形态 | 核心目标 |
| :--- | :--- | :--- |
| **Phase 1（当前）** | `v0.1.0-workspace-isolation` | 隔离 `contributors/` 工作区、清理历史冗余、建立开发版渐进式门户、跨 AI 规范与 PR 自动校验 |
| **Phase 2** | `v0.2.0-<slug>` | 用真实课题组论文实测对比两套写作技能，收敛出统一官方 `skills/` 草案 |
| **Phase 3** | `v0.3.0-<slug>` | 将大体积论文全文语料与一次性本机脚本从公开主仓解耦，统一自动化导出流水线 |
| **正式发布** | `v1.0.0-<brief-slug>` | 上线官方 `skills/` 与自动导出指南；根目录 `README` 切换为正式产品功能介绍（通过后缀自然避开历史 `v1.0.0–v1.1.2` Tag） |

</details>

<details>
<summary><b>2. 协作者制作规范与根目录文件规则</b> — 分支 / PR 5 条流程 · 根目录白名单 · 保密红线</summary>

### 2.1 Git 协作 5 条流程
1. **各用各的分支（严禁直推 `main`）**：主分支受保护；每人固定在自己的分支开发（如 `Ge-Xiang-branch`、`dev-姓名拼音`），AI 改动同样只提交到个人分支。
2. **开工前先同步 `main`**：开始新改动前先把最新 `main` 合并回个人分支。
3. **改完提 Pull Request（PR）**：发起 `个人分支 → main` 的 PR，等待 GitHub Actions 变绿并经导师审阅合并。
4. **遇冲突先看分支标记**：核对 `<<<<<<<` / `>>>>>>>` 对应分支，不确定先群里确认，**删净冲突标记后再提交**。
5. **守好各自责任区（宽松协同）**：日常技能、脚本与详版文档只改自己的 `contributors/<账号>/`；允许在 PR 中顺带更新根目录 `CHANGELOG.md` / `README`（保持精简），由 `.github/CODEOWNERS` 自动通知导师审核；严禁私改他人目录。

### 2.2 根目录准入白名单（CI 强制校验）
根目录仅允许存在以下项目级必需品，禁止堆放个人技能、测试脚本或长篇过程文档：
- **核心治理**：`README.md`、`README_zh.md`、`CHANGELOG.md`、`MAINTAINING.md`、`VERSION`
- **AI 与自动化**：`AGENTS.md`、`CLAUDE.md`、`.github/`（`CODEOWNERS` + `workflows/repo-check.yml`）
- **法务与护栏**：`LICENSE`、`NOTICE.md`、`.gitignore`、`.gitattributes`
- **协作者容器**：`contributors/`（内含 `BadGuy-hang/`、`xliu103/` 等独立子目录）

### 2.3 科研保密与质量红线
- 严禁提交未发表数据、样品代号、`.opju`/`.docx`/`.pdf`/`.xlsx` 原件、密钥或本机绝对路径（`C:\Users\<username>\`）。
- 每个 `SKILL.md` 必须具备合法 YAML 头（`name:` 与 `description:`），所有相对链接必须零死链。

</details>

<details>
<summary><b>3. 内置 AI 规范、版本命名与统一说明方法</b> — <code>AGENTS.md</code> + GitHub Actions · <code>v0/v1.x.y-&lt;slug&gt;</code></summary>

本开发版内置**“自动加载的 [AGENTS.md](AGENTS.md)（+ [CLAUDE.md](CLAUDE.md)）+ GitHub Actions [自动 PR 校验](.github/workflows/repo-check.yml)”**双保险，保证任何协作者用任何 AI 工具更新时遵循完全一致的规范：

### 3.1 `VERSION` 的渐进式结构与命名规范
版本号本身即按 **“阶段位 → 里程碑.修补 → 一句话说明”** 渐进式编码（`VERSION` 不带 `v`，Git Tag / Release 压缩包 `GEMScript-v<VERSION>.zip` / 详版文件 `v<VERSION>.md` 统一带 `v` 前缀）：

| 阶段 | 改动级别 | 格式 | 示例 |
| :--- | :--- | :--- | :--- |
| **开发版** | 实质改动 / 重构 / 里程碑 | `v0.MINOR.PATCH-<brief-slug>` | `v0.1.0-workspace-isolation` |
| **开发版** | 极小修补（错别字/单行链接/微调） | `v0.MINOR.PATCH-minor-patch` | `v0.1.1-minor-patch` |
| **正式版** | 正式发布与功能迭代（避开旧 Tag） | `v1.MINOR.PATCH-<brief-slug>` | `v1.0.0-unified-release` |
| **正式版** | 极小修补 | `v1.MINOR.PATCH-minor-patch` | `v1.0.1-minor-patch` |

- 除极小修补固定命名为 `minor-patch` 外，AI 必须自动在版本号后附 1–4 词英文 kebab-case 简要说明；常规 PR 先登记在 `CHANGELOG.md` 的 `## Unreleased`，不擅自升 `VERSION` 以防多人冲突。

### 3.2 统一说明格式（AI 自动遵循）
- **改动日志条目**：`- **[模块/目录]** <动词开头的一句话核心改动说明>（[详版链接（如有）]）`（长篇细节下沉，不塞进根目录；历史 `v1.0.0–v1.1.2` 始终仅留链接索引）。
- **Commit 标题**：`<type>(v<VERSION>): <简明说明>`（`feat` / `fix` / `refactor` / `docs` / `chore`）。
- **PR 描述 4 要素**：① 改动范围 ② 与 `CHANGELOG.md` 一致的简明摘要 ③ 下沉详版链接（如有） ④ 脱敏与校验状态。

</details>

<details>
<summary><b>4. 如何 Review 改动日志与 PR</b> — 3 步 1 分钟渐进式检查清单</summary>

1. **L0 查机器护栏**：先看 PR 的 **Repo Governance Check** 是否绿灯（自动拦截根目录越界、敏感扩展名、`VERSION` 格式错误、缺失 YAML 头、死链与本机路径泄露）。
2. **L1 扫读 [CHANGELOG.md](CHANGELOG.md)**：核对版本后缀（`<brief-slug>` / `minor-patch`）是否准确、每条是否保持 1–2 行精炼且无长文污染根目录、以及 `VERSION` 与顶部版本条目一致。
3. **L2 按需下钻**：仅点开涉及的 `contributors/<账号>/` 下改动文件或下沉详版链接，核查科学逻辑与脱敏合规性后合并。

</details>

---

自有代码采用 [MIT](LICENSE)，自有文档采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，第三方授权边界见 [NOTICE.md](NOTICE.md)。

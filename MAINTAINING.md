# GEMScript 维护与治理手册（Maintaining Guide）

[中文开发版首页](README_zh.md) · [English](README.md) · [改动日志](CHANGELOG.md) · [AI 协作宪章](AGENTS.md)

本文件为仓库 L2 维护细则，详细规定版本命名、渐进式披露写作标准、日常 PR 协作与正式版切换流程。

---

## 1. 版本号与版本文件名规范

- `VERSION` 文件只写单行版本字符串（不带 `v` 前缀）；Git Tag、Release 标题与发版文件名统一加 `v` 前缀（如 `GEMScript-v0.1.0-workspace-isolation.zip`）。
- **强制后缀规则**（由 [.github/workflows/repo-check.yml](.github/workflows/repo-check.yml) 正则强制校验）：
  - **正则**：`^(0|1)\.\d+\.\d+-(minor-patch|[a-z0-9]+(?:-[a-z0-9]+){0,3})$`
  - **开发版（`0.MINOR.PATCH-<slug>`）**：重构与收敛期间统一以 `0.` 开头。完成阶段里程碑或结构变更时 `MINOR + 1` 并归零 `PATCH`；同一里程碑内增量改动 `PATCH + 1`。
  - **极小修补（`-minor-patch`）**：错别字、单行断链、纯格式微调等极小改动统一命名为 `0.x.y-minor-patch`（正式版为 `1.x.y-minor-patch`）。
  - **其他全部版本（`-<brief-slug>`）**：AI 或维护者必须在版本号末尾附带 **1–4 个英文小写短词（kebab-case）**，直观概括本次版本核心改动（例如 `0.1.0-workspace-isolation`、`0.2.0-skill-convergence`、`1.0.0-unified-release`）。
  - **为何正式版从 `1.0.0-<brief-slug>` 起步**：仓库历史已公开发布过 `v1.0.0`、`v1.1.0`、`v1.1.1`、`v1.1.2` 四个旧 Tag（不可覆写或删除，确保历史 Release 链接永久有效）。强制携带 `-<brief-slug>` / `-minor-patch` 后缀后，正式版既可名正言顺从 `v1.0.0-...` 起步，又在 `v1.0.x` 与 `v1.1.x` 全生命周期内零冲突。

---

## 2. 人机双端渐进式披露标准

项目内所有文档与技能模块必须遵循三层渐进式披露（Progressive Disclosure）：

1. **L0 · 顶层门户（根目录 `README.md` / `README_zh.md` / `AGENTS.md`）**：
   - 人类可在 30 秒内读清项目阶段、规则与跳转入口；
   - `AGENTS.md` 严控在 1,000 Tokens 以内，避免污染每个 AI 会话的上下文窗口。
2. **L1 · 索引与路由层（`CHANGELOG.md`、各 `SKILL.md` 入口）**：
   - `CHANGELOG.md` 每条改动控制在 1–2 行，历史旧版本仅留一行表格索引 + 详版链接；
   - `SKILL.md` 负责任务识别与按需路由，明确告诉 AI 仅读取当前步骤必需的 `references/` 模块。
3. **L2 · 按需详版层（`contributors/*`、`references/*`、版本报告与本手册）**：
   - 长篇架构图、回归分析、语料核对脚本与具体写作规范全部下沉至本层，按链接按需查阅。

---

## 3. 日常维护与宽松协同 PR 流程

1. **同步主线**：开工前在个人分支执行 `git pull origin main`（或在 GitHub Desktop 中将 `main` 合并进个人分支）。
2. **限定改动范围**：
   - 技能、脚本与工作区文档仅在本人 `contributors/<账号>/` 下修改；
   - 宽松协同：可在个人 PR 中顺带更新根目录 `CHANGELOG.md`（在 `Unreleased` 下追加 1–2 行摘要）或必要 `README` 条目；`.github/CODEOWNERS` 会自动通知 `@Xiang-Ge-gzu` 审核。
3. **局部复核（按工作区按需执行）**：
   - 改动 `contributors/BadGuy-hang/ge-lab-writing/` 后，从仓库根目录运行：
     ```shell
     python -X utf8 contributors/BadGuy-hang/export_guide.py
     python -X utf8 contributors/BadGuy-hang/training/check_public.py
     python -X utf8 contributors/BadGuy-hang/training/calibration/round-01/check.py
     ```
   - 改动 `contributors/xliu103/` 后，核对 `HANDOVER.md` 四条红线（脱敏、引文核对、中英同步、Origin/Word 安全约束）。
4. **提交与 PR 验收**：
   - 检查 `git status` 与 `git diff --cached --stat`，确认无未发表数据或二进制文件；
   - 推送个人分支并发起向 `main` 的 PR；
   - 确认 GitHub Actions `Repo Governance Check` 全部绿灯，按 [README_zh.md](README_zh.md#4-如何-review-改动日志与-pr) 完成 3 步 Review 后合并。

---

## 4. 迈向正式版（`v1.0.0-<brief-slug>`）切换清单

当 Phase 2（真实论文实测对比与技能收敛）和 Phase 3（大体积语料与一次性脚本解耦）完成后，按以下步骤切入正式版：

1. 在根目录启用官方统一目录 `skills/`（及自动化导出的 `guides/`），同步在 [.github/workflows/repo-check.yml](.github/workflows/repo-check.yml) 的根目录白名单中放行。
2. 将根目录 `README.md` / `README_zh.md` 从“开发版治理门户”切换为面向最终用户的**产品功能介绍与双端安装指南**，开发协作规范保留在 `MAINTAINING.md` 与 `AGENTS.md`。
3. 核对脱敏与授权范围（[NOTICE.md](NOTICE.md)），将 `VERSION` 更新为 `1.0.0-<brief-slug>`（例如 `1.0.0-unified-release`），归档 `CHANGELOG.md`，创建同名 `v1.0.0-<brief-slug>` Tag 与 GitHub Release。

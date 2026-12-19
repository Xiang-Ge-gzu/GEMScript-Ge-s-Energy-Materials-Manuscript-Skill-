# GEMScript 维护与治理手册（详版）

[开发版首页（中文）](README.md) · [English](README_en.md) · [改动日志](CHANGELOG.md) · [AI 宪章](AGENTS.md)

> 本文件按渐进式披露组织：默认仅展示 4 个专题标题，按需点击展开对应操作细则。

<details>
<summary><b>1. 版本号与版本文件名细则</b>（<code>VERSION</code> 三层渐进式结构 · 正则校验 · 规避旧 Tag 原理）</summary>

- **`VERSION` 本身即三层渐进式信息**：`阶段位(0开发/1正式)` + `里程碑.修补(MINOR.PATCH)` + `一句话后缀(-brief-slug 或 -minor-patch)`，读一行即可知道版本阶段、量级与改动主题。
- **CI 强制正则**（[.github/workflows/repo-check.yml](.github/workflows/repo-check.yml)）：
  `^(0|1)\.\d+\.\d+-(minor-patch|[a-z0-9]+(?:-[a-z0-9]+){0,3})$`
- **统一复用 `v<VERSION>`**：`VERSION` 写无 `v` 字符串（如 `0.1.0-workspace-isolation`）；Git Tag（`v0.1.0-workspace-isolation`）、Release 压缩包（`GEMScript-v0.1.0-workspace-isolation.zip`）与独立版本说明文件（`v0.1.0-workspace-isolation.md`）全部复用同一标识。
- **极小修补 vs 实质版本**：错别字、单行链接、格式微调统一用 `-minor-patch`；其余版本 AI 必须附 1–4 词英文 kebab-case 摘要。常规 PR 先写入 `CHANGELOG.md` 的 `## Unreleased` 不擅自升 `VERSION`，防止多人并行改号冲突。
- **正式版为何从 `v1.0.0-<brief-slug>` 起步**：历史已公开发布 `v1.0.0`、`v1.1.0`、`v1.1.1`、`v1.1.2`（永久保留不覆写）。强制携带后缀既让正式版名正言顺以 `1.0.0` 起步，又在 `v1.0.x` 与 `v1.1.x` 全周期零 Tag 冲突。

</details>

<details>
<summary><b>2. 人机双端渐进式披露写作规范</b>（首页总览 / 折叠索引 / 子目录详版）</summary>

1. **顶层一屏首页**（`README.md`、`README_en.md`、`AGENTS.md`、`VERSION`）：
   - `README.md`（默认中文）与 `README_en.md`（英文）未点开折叠时应控制在一屏左右，开篇说明渐进式披露阅读法、当前阶段与双路线图；中英文保持同步。
   - `AGENTS.md` 严格控制在 **600 Tokens 以内**，确保每个 AI 会话零负担加载。
2. **折叠与索引层**（`CHANGELOG.md`、各 `SKILL.md` 入口）：
   - `CHANGELOG.md` 默认只露出版本名 + 一句话结论，明细条目与历史版本表收进 `<details>` 并链接下沉文件。
   - `SKILL.md` 入口保持轻量，通过相对链接按需引导 AI 加载 `references/`。
3. **子目录详版文档**（`contributors/*`、`references/*`、版本报告与本手册）：
   - 长篇架构图、回归表、语料说明与历史日志归档全部放在子目录，平时不占用首页视觉与 AI 上下文注意力。

</details>

<details>
<summary><b>3. 日常维护、局部复核与 PR 流程</b></summary>

1. **同步主线**：在个人分支合并最新 `main`。
2. **限定范围（宽松协同）**：日常改动仅在本人 `contributors/<账号>/` 下进行；允许在 PR 中顺带按规范更新根目录 `CHANGELOG.md`（`## Unreleased`）或必要 `README` 条目，`.github/CODEOWNERS` 自动通知 `@Xiang-Ge-gzu` 审核。
3. **工作区局部复核命令**：
   - 修改 `contributors/BadGuy-hang/ge-lab-writing/` 后，从仓库根目录运行：
     ```shell
     python -X utf8 contributors/BadGuy-hang/export_guide.py
     python -X utf8 contributors/BadGuy-hang/training/check_public.py
     python -X utf8 contributors/BadGuy-hang/training/calibration/round-01/check.py
     ```
   - 修改 `contributors/xliu103/` 后，对照 [contributors/xliu103/HANDOVER.md](contributors/xliu103/HANDOVER.md) 核验四条红线。
4. **提交与 PR**：按 `<type>(v<VERSION>): <简明说明>` 提交，推至个人分支发起 PR，确认 **Repo Governance Check** 绿灯后完成 3 步 Review 合并。

</details>

<details>
<summary><b>4. 正式版（<code>v1.0.0-&lt;brief-slug&gt;</code>）切换清单</b></summary>

待 Phase 2（真实论文实测对比与技能收敛）和 Phase 3（语料与一次性脚本解耦）完成后执行：

1. 在根目录启用官方统一 `skills/`（及自动导出 `guides/`），同步更新 [.github/workflows/repo-check.yml](.github/workflows/repo-check.yml) 根目录白名单。
2. 将根目录 `README.md`（中文）/ `README_en.md`（英文）切换为面向最终用户的**渐进式产品功能门户**，开发维护规范保留在本手册与 [AGENTS.md](AGENTS.md)。
3. 复核脱敏与授权范围（[NOTICE.md](NOTICE.md)），更新 `VERSION` 为 `1.0.0-<brief-slug>`（如 `1.0.0-unified-release`），归档 `CHANGELOG.md`，创建同名 Tag 与 GitHub Release。

</details>

# GEMScript

**Ge’s Energy Materials Manuscript Skill · 能源材料论文写作与润色**

把口述中文、英文草稿或中英混合笔记整理为可逐段审阅的学术英文。适用于能源材料和电化学论文、图注、补充信息、投稿信及返修信。

[单文件指南](跨平台写作指南.md) · [Skill 入口](ge-lab-writing/SKILL.md) · [版本记录](CHANGELOG.md) · [维护说明](MAINTAINING.md)

## 快速使用

- **对话式 AI**　上传 [跨平台写作指南.md](跨平台写作指南.md)，要求助手按指南处理稿件。
- **支持 SKILL.md 的工具**　导入整个 [ge-lab-writing](ge-lab-writing/) 目录，保留 references 子目录。具体安装位置取决于平台。

试用以下模拟数据。

> 请按 GEMScript 处理以下结果段，输出三版对照。相同测试条件下，对照组的容量保持率为 82%，改性组为 91%。目前还没验证具体机制。

| 中文整理稿 | 初版英文 | 最终英文稿 |
|---|---|---|
| 相同条件下，对照组和改性组的容量保持率分别为 82% 和 91%。具体机制尚未验证。 | Under identical test conditions, capacity retention was 82% for the control and 91% for the modified sample. The mechanism has yet to be verified. | Under identical test conditions, the modified sample exhibited a capacity retention of 91%, 9 percentage points higher than that of the control (82%). The underlying mechanism remains to be verified. |

短文逐段对照，长文分三个完整区块。两版英文都由 AI 生成，需作者复核。请注明目标期刊和稿型。无法核验的投稿要求会单独列出。

## 工作方式

1. 核对原始数据、比较基准、术语、否定和不确定性。
2. 形成学术英文初稿，再按人工修订经验和同章节加权统计调整文风。
3. 检查数值、证据强度、期刊要求和图表引用，交付三版对照。

## 数据与版本

该仓库只分发写作规则、汇总偏好和指南生成脚本。原始论文、未发表稿件、Word 批注和私人语料在受控环境中维护。不要把稿件贴进公开 Issue、PR 或提交记录。规则校准不涉及模型权重更新。

## 方法参考

写作和期刊核查流程参考 [Nature Skills](https://github.com/Yuan1z0825/nature-skills) 与 [Scientific Agent Skills](https://github.com/K-Dense-AI/scientific-agent-skills)。期刊指标来源及加权方法见 [统计说明](ge-lab-writing/references/weighted.md)。无需运行第三方仓库程序。

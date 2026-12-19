# GEMScript v1.1.2 · 科学翻译与按需加载

2026-12-17 · [BadGuy-hang](https://github.com/BadGuy-hang) · [Release](https://github.com/Xiang-Ge-gzu/GEMScript-Ge-s-Energy-Materials-Manuscript-Skill-/releases/tag/v1.1.2)

## 使用变化

- 中文口述、中英混合稿与英文稿共用一套初版流程。根据章节选择规则，按原稿核对主体、试剂角色、条件、单位、比较基准和证据强度。
- 仅在初版结合证据提炼研究意义、提出机理解释或突出设计差异。未经支持的解释留在正文外。方法段和图注不添加这些内容。
- 冻结初版的科研主张后，Ge 风格终稿只调整语言。若发现初版有科学错误，回到初版修正两版。只校对语法时不扩写。
- 默认提供中文整理稿、初版英文和终稿。例句与权重只在需要时读取。未引入 RAG，未更新模型参数。

## 安装及试用

支持目录式 Skill 的工具请解压 GEMScript-Skill-v1.1.2.zip，用其中的 ge-lab-writing 整个目录替换旧版，保留 references。其他平台可用 GEMScript-Guide-v1.1.2.md 替换旧指南。二者选一个即可。新建会话后试用下列模拟输入。

> 写一段结果，提供三版对照。在相同条件下，对照组容量保持率为 82%，改性组为 91%。原因尚未验证。

两版英文都应保留各组的数值及原因未验证这一限制。差值为 9 个百分点。不要补充未经测量的机理。

## 规则文件读取量

按 o200k_base 计量，换行统一为 LF，每份选定文件只计一次。v1.1.1 常规论文路径计入 SKILL、workflow、weighted、ge-style 和 english-patterns，共 7,398 Tokens。v1.1.2 普通论文路径为 SKILL、workflow、对应章节和 style，按需加读 enhancement。入口由 1,534 降至 894 Tokens。

|任务|v1.1.2 Tokens|相比旧版论文路径减少|
|---|---:|---:|
|摘要含增强|2,108|71.5%|
|方法|1,809|75.5%|
|讨论含增强|2,100|71.6%|
|结论含增强|2,078|71.9%|
|讨论含增强，另查句型与权重|4,927|33.4%|

以上为规则文本的静态计量，不含稿件、对话、输出和工具开销。实际节省取决于平台是否逐文件读取。上传完整单文件指南仍会占用全文长度。

## 回归范围与限制

使用首轮校准的 7 段文本，包括 2 段摘要、4 段实验和 1 段结论。只有摘要和结论有教师修订。65 个 Word 修订标记对应 16 组修改。历史稿产生于 v1.1.1 校准前，未直接当作该版输出。

同一助手在已知验收要求的同一会话中按两版规则复写。两套初稿与终稿均通过每套 58 项文本检查，另核对初版到终稿的数字和引文。4 段方法稿复用了相同表达。本次拟写的 14 项历史检查点及 7 项新增边界示例通过断言检查。测试脚本最初未检出“趋近于零”被误改成“为零”，收紧断言后，7 处定向改错全部检出。

这项回归验证保存的示例和规则边界，未独立盲测，无法据此估计翻译准确率提升。后续需用未见新稿进行隔离评测。

## English summary

The first draft can explain significance, interpret mechanisms and highlight design differences when supported by evidence. The Ge-style pass preserves all scientific claims. For local use, replace the complete skill folder. For chat platforms, replace the previous Markdown guide. File-level savings depend on selective loading. Both sets of saved rewrites passed the same checks in a single session. This was not a blinded comparison of translation accuracy.

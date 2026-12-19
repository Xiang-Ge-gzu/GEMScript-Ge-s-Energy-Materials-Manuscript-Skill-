# 训练与复核

[论文及 SI](data/) · [修订对照](data/revisions.md) · [投稿信](data/letters.md)

可独立运行 check_public.py。其余脚本为原始处理流程的源码参考，含历史调试程序，依赖本地档案和配置。请勿将未经清洗的新增原件提交到公开仓库。

| 阶段 | 文件 |
|---|---|
| 清单与去重 | queue_status.py、inspect_inbox.py |
| 原文解析和逐页核验 | extract_papers.py、paper_library.py、check_papers.py、import_word.py |
| 修订与投稿信 | redlines.py、build_review.py、cover_letters.py |
| 段落与清洗 | segments.py、chapter_map.txt、corpus.py、build_corpus.py |
| 表达分布与加权 | measure_style.py、weight_style.py、[论文权重](论文权重.csv)、[加权词组](加权词组.csv) |
| 核验与导出 | verify_corpus.py、[export_guide.py](../export_guide.py) |

脚本包含历史调试、抓取与一次性修补代码。不要批量执行。adjust.py 会编辑 corpus.py，convert.py 可能覆盖已核对的正文。公开语料复核请使用 [工作区说明](../README_zh.md#training) 或 [训练流程指引](../训练流程指引.md#verify) 中的命令。

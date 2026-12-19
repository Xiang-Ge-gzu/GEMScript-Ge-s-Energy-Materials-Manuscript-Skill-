# Round 01 · 第一版强化训练

[七组对照 / Parallel texts](强化训练语料.md) · [修订记录 / Tracked changes](修订记录.md) · [逐项分析 / Edit analysis](逐条分析.md) · [报告 / Report](分析报告.md) · [回归样例 / Test cases](回归样例.md)

[修订表 / Edit table](修订分析.csv) · [历史用例 / Corpus evidence](历史语料对照.csv)

两段摘要和一段结论含人工修订。四段实验材料仅用于防回退检查。65 个修订标记归为 16 组，原因由上下文推断。AI 终稿、老师修订和作者拟定的示范分开保存。

These independent test passages calibrate writing instructions. The 65 tracked changes are grouped into 16 editorial decisions. Explanations are inferred, and the four unedited passages are controls. These data are separate from the original 189 examples.

从仓库根目录复核 / Verify from the repository root:

```shell
python -X utf8 contributors/BadGuy-hang/training/calibration/round-01/check.py
```

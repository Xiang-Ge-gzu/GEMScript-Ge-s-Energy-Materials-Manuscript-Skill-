from pathlib import Path
import csv, json, re
d = Path(__file__).resolve().parent
def read(name):
    return (d/name).read_text("utf-8-sig")
blocks = read("强化训练语料.md").split("### 段落 ")[1:]
assert len(blocks) == 7 and [b[:2] for b in blocks if "ge老师修订后" in b] == ["01","02","07"]
marks = re.findall(r'(?m)^(\d{3}) (插入|删除) (".*")$', read("修订记录.md"))
rows = list(csv.reader(read("修订分析.csv").splitlines()))[1:]
assert len(rows) == len(marks) == 65 and len({r[4] for r in rows}) == 16
assert sum(op == "插入" for _,op,_ in marks) == 36
report = read("逐条分析.md")
for (num, op, raw), row in zip(marks, rows):
    assert [num, op, json.loads(raw)] == [row[0], row[2], row[3]]
    assert row[-1] in report
assert len(re.findall(r"(?m)^\|T\d+", read("回归样例.md"))) == 14
print("Verified 7 passages, 65 edits, 16 groups, 14 test cases.")

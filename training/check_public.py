"""Recompute paper-level phrase coverage directly from the published Markdown."""
import csv
import re
from pathlib import Path

root = Path(__file__).resolve().parent
data = root / "data"

def rows(name):
    with (root / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.reader(f))[1:]

papers = {}
for path in sorted((data / "papers").glob("*.md")):
    intro, *parts = re.split(r"(?m)^## (.+)$", path.read_text("utf8"))
    genre = intro.splitlines()[2].split(" · ")[1]
    papers[path.stem] = (genre, dict(zip(parts[::2], parts[1::2])))

meta = {i: (int(y), int(rank)) for i, y, _, _, rank, _, _ in rows("论文权重.csv")}
latest = max(y for y, _ in meta.values())
journals = {re.sub("[^a-z0-9]", "", j.lower().removeprefix("the ").replace("&", "and").replace("j. mater. chem. a", "journal of materials chemistry a")) for _, _, j, *_ in rows("论文权重.csv")}
weights = {i: 2 ** ((y-latest)/3) * (2-(rank-1)/max(1, len(journals)-1)) if y>2018 else 0 for i,(y,rank) in meta.items()}
assert set(meta) == set(papers) and len(papers)==39
assert sum(len(x[1]) for x in papers.values()) == 228
assert len(list((data / "si").glob("*.md"))) == 11
assert len(re.findall(r"(?m)^## S\d+", (data / "revisions.md").read_text("utf8"))) == 189
assert len(re.findall(r"(?m)^## 投稿信修订", (data / "letters.md").read_text("utf8"))) == 8
checks = rows("加权词组.csv")
for genre, section, phrase, raw, weighted, count, total, ids in checks:
    rx = re.compile(r"(?<![a-z])(?:" + phrase + r")(?![a-z])", re.I)
    pool = {i: texts[section] for i,(g,texts) in papers.items() if g==genre and texts.get(section)}
    matches = {i for i,t in pool.items() if rx.search(t)}
    active = {i for i in matches if weights[i]}
    rate = sum(weights[i] for i in active) / sum(weights[i] for i in pool)
    assert active == set(ids.split()) and int(count)==len(active), (section, phrase, active.symmetric_difference(ids.split()))
    assert int(total)==sum(weights[i]>0 for i in pool)
    assert abs(len(matches)/len(pool)-float(raw))<0.0000501, (section, phrase)
    assert abs(rate-float(weighted))<0.0000501, (section, phrase, rate, weighted)
print("Verified 39 papers, 228 sections, 11 SI excerpts, 189 edits, 8 letter excerpts and", len(checks), "phrase rows.")

from measure_style import *
from zipfile import ZipFile
import hashlib
def check(p):
 h=json.loads((p/'已清洗.json').read_text('utf8'))
 assert len(set(r['doi'] for r in h.values()))==len(h)
 r=[json.loads(t) for t in (p/'语料.jsonl').read_text('utf8').splitlines()]
 assert len({(t['id'],t['section']) for t in r})==len(r)
 with ZipFile(p/'清洗后论文.zip') as z:
  assert len(z.namelist())==len(h) and not z.testzip()
  for i,v in h.items():
   assert v['hash'] in [hashlib.sha256(f.read_bytes()).hexdigest() for f in (P/i).glob('*') if f.name in ['inbox.docx','inbox.pdf','main.pdf']]
   assert set(v['tokens'])==set(data[i])
   doc=z.read(i+'.md').decode().replace('\r\n','\n')
   for k,s in data[i].items():
    assert s in doc and s in (base/'分章'/(names[k].replace(' ','_')+'.md')).read_text('utf8')
    assert len(tok(s))==v['tokens'][k]
    assert not re.search(r'(?i)\bxxx+\b|^references$|<!--|[\ue000-\uf8ff]|©|@[\w-]+\.\w+|https?://',s),i
    assert any(x['id']==i and x['section']==names[k] and x['text']==s for x in r)
 print(p,len(h),len(r),len({q['id'] for q in r if q['genre']=='研究'}))
check(base/'首批34篇');check(base)
for f in [base/'索引.md',base/'写作风格分析.md',Path('ge-lab-writing/SKILL.md')]:
 for path in re.findall(r'\]\(([^)]+)\)',f.read_text('utf8')):
  if '清单.md' not in path:assert (f.parent/path).exists(),path
import sys
for f in ([] if '--portable' in sys.argv else Path('ge-lab-writing').rglob('*.md')):
 assert f.read_bytes()==(Path.home()/'.codex/skills'/f).read_bytes()
print('Verified')

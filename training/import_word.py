from redlines import parse,labels
from collect import *
import shutil,hashlib
def import_word(i,f):
 p=P/i
 a,b,c=parse(f)
 paras={n:s.strip() for part,o,s,n in a if part=='document' and s.strip() and s.strip()!='〔图〕'}
 norm=lambda s:re.sub('[^a-z0-9]','',s.lower())
 assert any(norm(titles[i])==norm(t) for t in list(paras.values())[:7])
 dest=p/'inbox.docx'
 if not dest.exists():shutil.copyfile(f,dest)
 assert f.read_bytes()==dest.read_bytes()
 (C/(i+'.layout.sha256')).write_text(hashlib.sha256(dest.read_bytes()).hexdigest())
 header=['# '+titles[i],f'Word 修订后视图 · [原件](inbox.docx) · [改动](修订记录.md) · [DOI](https://doi.org/{D[i]})']
 (p/'main.md').write_text('\n\n'.join(header+list(paras.values())),'utf8')
 notes=['# '+i+' · Word 原始修订','本稿单列，不并入首批 189 组。正文使用修订后视图，原件未修改。']
 for part,o,s,n in a:
  edits=[(t,who,date,v) for j,t,who,date,cid,v,sec in b if j==n]
  if not edits:continue
  notes.extend([f'## P{n}','**原文** '+o,'**改后** '+s])
  for t,who,date,v in edits:
   role='ge老师' if who in ('Ge Xiang','Xiang Ge','gexiang') else '学生'
   notes.append('- '+role+' · '+date+' · '+labels.get(t,t)+' '+json.dumps(v,ensure_ascii=False))
 for n,cid,who,date,v,q in c:notes.append(f'批注 {cid} · P{n} · {q} → {v}')
 (p/'修订记录.md').write_text('\n\n'.join(notes),'utf8')
 card=p/'meta.md';s=card.read_text('utf8')
 if '](main.md)' not in s:card.write_text(s.replace('\n\n','\n\n[阅读正文](main.md)\n\n',1),'utf8')
if __name__=='__main__':import_word('N03',next(Path('未参与训练').glob('Asymmetric*.docx')))

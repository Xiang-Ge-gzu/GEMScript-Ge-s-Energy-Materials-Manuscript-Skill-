from measure_style import *
from collect import D
from zipfile import ZipFile,ZIP_DEFLATED
from datetime import datetime
from style_data import pairs
import subprocess
root=Path('未参与训练');root.mkdir(exist_ok=True)
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def save(p,s):
 p.parent.mkdir(exist_ok=True,parents=True)
 p.write_text(s.rstrip()+'\n','utf8')
def export():
 assert set(papers)==set(mapping)==set(data),set(papers)^set(mapping)
 stats={};files=[];references=[];idx=['# 写作语料索引','','[投稿信档案](投稿信/索引.md) · [写作分析](写作风格分析.md) · [词组分布](词组分布.csv) · [改稿对照](改稿对照.csv) · [待处理](../未参与训练/清单.md)','','按章节阅读：'+' · '.join(f'[{v}](分章/{v.replace(" ","_")}.md)' for v in names.values()),'','|论文|体裁|章节与词元数|原件|','|---|---|---|---|']
 for i,d in data.items():
  p=P/i;pdf=p/'inbox.pdf' if (p/'inbox.pdf').exists() else p/'main.pdf'
  if not pdf.exists():pdf=p/'inbox.docx'
  assert pdf.exists() and digest(pdf)==(Path('cache')/(i+'.layout.sha256')).read_text().strip()
  h=(p/'meta.md').read_text('utf8').splitlines()[0][2:];typ='综述' if 'V' in d else '研究'
  assert all(len(tok(d[k]))>=40 for k in ['A','C','I',('V' if typ=='综述' else 'R')]),i
  assert not re.search(r'@[\w-]+\.\w+|https?://|www\.|©|all rights reserved|^references$|et al\. Chemical Engineering|View Article Online|Electronic supplementary information \(ESI\) available|<br>|\.doi\.org/',str(d),re.I),i
  stats[i]={'doi':D[i],'hash':digest(pdf),'title':h,'type':typ,'version':'Word 修订稿' if pdf.suffix=='.docx' else '作者稿或校样' if i in {'G08','G12','G15','G18','B03','B08','B11'} else '本地稿','tokens':{k:len(tok(t)) for k,t in d.items()}}
  summary=' · '.join(k+str(len(tok(d[k]))) for k in names if k in d)
  idx.append(f'|[{i} · {h}](分篇/{i}.md)|{typ}|{summary}|[原件](../已分析文档库/{i}/{pdf.name})|')
  f=base/'分篇'/f'{i}.md'
  body='\n\n'.join('## '+v+'\n\n'+d[k] for k,v in names.items() if k in d)
  save(f,'# '+h+'\n\n'+i+' · '+typ+' · DOI '+D[i]+'\n\n'+body);files.append(f)
  references.extend(json.dumps({'id':i,'doi':D[i],'section':names[k],'genre':typ,'text':t},ensure_ascii=False) for k,t in d.items())
 for k,v in names.items():
  f=base/'分章'/(v.replace(' ','_')+'.md')
  save(f,'# '+v+'\n\n'+'\n\n'.join('## '+i+' · '+stats[i]['type']+' · '+stats[i]['title']+'\n\n'+d[k] for i,d in data.items() if k in d))
 save(base/'索引.md','\n'.join(idx).replace('按章节阅读：','按章节阅读　')+'\n\nA 摘要，I 引言，M 方法，R 结果与讨论，C 结论，F 图注，V 综述主体。缺席的章节没有补造。')
 save(base/'语料.jsonl','\n'.join(references))
 with ZipFile(base/'清洗后论文.zip','w',ZIP_DEFLATED) as z:
  for f in files:z.write(f,f.name)
 with ZipFile(base/'清洗后论文.zip') as z:assert z.testzip() is None and len(z.namelist())==len(stats)
 subprocess.run([sys.executable,'-X','utf8','measure_style.py'],stdout=subprocess.DEVNULL,check=True)
 with (base/'改稿对照.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['匹配式','该表达增加的段落','该表达减少的段落','增加样本','减少样本'])
  for t in phrases+['indicating','show']:
   rg=re.compile(r'(?<![a-z])(?:'+t+r')(?![a-z])',re.I)
   counts=[(f'S{j:03}',len(rg.findall(c))-len(rg.findall(b))) for j,(_,_,b,c) in enumerate(pairs,1)]
   add=[j for j,n in counts if n>0];rem=[j for j,n in counts if n<0]
   w.writerow([t,len(add),len(rem),' '.join(add),' '.join(rem)])
 with (base/'位置核验.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(['编号','章节','Herein 首次出现的字符位置比例','末句含 expected to','原文末句'])
  for i,d in research.items():
   for k in 'AIC':
    m=re.search(r'\bherein\b',d[k],re.I);pos=m.start() if m else -1;last=split(d[k])[-1]
    w.writerow([i,k,round(pos/len(d[k]),4) if pos>=0 else '',int('expected to' in last.lower()),last])
 print('files',len(stats),'sections',len(references),'tokens',sum(sum(r['tokens'].values()) for r in stats.values()))
 save(base/'已清洗.json',json.dumps(stats,ensure_ascii=False,indent=1))
if __name__=='__main__':export()

from corpus import *
from statistics import median
import csv
research={i:d for i,d in data.items() if 'V' not in d}
from functools import lru_cache
@lru_cache(None)
def hits(i,k,t):
 return len(re.findall(r'(?<![a-z])(?:'+t+r')(?![a-z])',research[i].get(k,''),re.I))
def vals(k,t):
 return [i for i in research if hits(i,k,t)]
def split(t):
 t=re.sub(r'(?i)\b(figs?|e\.g|i\.e|vs|eqs?|al|ref|no)\.',r'\1',t)
 return [s for s in re.split(r'(?<=[.?!])\s+(?=[A-Z])|\n\n+',t) if len(tok(s))>=5]
phrases=re.split(r'\|(?![^()]*\))','herein|herein, we|herein, we report|in this work|this work|we|our|is expected to|are expected to|expected to|is anticipated to|provide|general|guidance|strategy|based on|due to|using|by using|enabled by|realiz(?:e|ing|ed|ation)|achiev(?:e|ed|ing|ement)|hinder(?:s|ed|ing)?|challeng(?:e|es|ing)|limited by|suffer(?:s|ed)? from|however|although|despite|therefore|thus|meanwhile|furthermore|in addition|accordingly|consequently|for comparison|compared with|compared to|higher than|lower than|as shown in|as can be seen|illustrat(?:es|ed|ing)|shows?|indicat(?:e|es|ed|ing)|suggest(?:s|ed|ing)?|demonstrat(?:e|es|ed|ing)|confirm(?:s|ed|ing)?|can be attributed to|attributed to|consistent with|to investigate|to further|to demonstrate|in order to|it is worth noting|it should be noted|in summary|in conclusion|for the first time|novel|excellent|significantly|superior|were prepared|was prepared|was used|were used|was performed|were performed|schematic illustration|electrochemical performance|working mechanism|practical application(?:s)?|wider application(?:s)?')
if __name__=='__main__':
 print('total',sum(len(tok(s)) for d in data.values() for s in d.values()))
 for k in names:
  items=[t[k] for t in data.values() if k in t]
  lens=[len(tok(s)) for s in items];ss=[len(tok(s)) for t in items for s in split(t)]
  print(k,len(items),sum(lens),median(lens),int(median(ss)),len([i for i,d in research.items() if k in d]))
 with (base/'词组分布.csv').open('w',encoding='utf-8-sig',newline='') as f:
  writer=csv.writer(f);writer.writerow(['匹配式','章节','涉及论文','可统计篇数','出现次数','论文编号'])
  for t in phrases:
   counts=[]
   for k in 'AIMRCF':
    ids=vals(k,t);ct=sum(hits(i,k,t) for i in ids)
    writer.writerow([t,names[k],len(ids),sum(k in d for d in research.values()),ct,' '.join(ids)])
    counts.append(len(ids))
   if max(counts)>=6: print(t,*counts)
 for k in 'AIC':
  print(k,[(t,len(vals(k,t)),sum(i.startswith('B') for i in vals(k,t))) for t in ['herein','expected to','this work','we','based on']])
 print([(i,d['A'].split('. ')[-1][:32]) for i,d in research.items()])

from measure_style import *
import html
def norm(s):
 return re.sub('[^a-z0-9]','',html.unescape(s).lower().removeprefix('the ').replace('&','and').replace('j. mater. chem. a','journal of materials chemistry a'))
jif={norm(r[0]):r[4] for r in list(csv.reader(open('写作语料/JCR2025.csv',encoding='utf-8-sig')))[1:] if len(r)>4}
rows={}
for i in data:
 j,y=(P/i/'meta.md').read_text('utf8').splitlines()[6].split(' · ')
 v=jif.get(norm(j))
 if not v:print(i,j)
 rows[i]=(int(y),html.unescape(j),v)

assert set(rows)==set(papers)
journals={norm(j):float(v) for y,j,v in rows.values() if v}
latest=max(y for y,j,v in rows.values())
weights={}
with (base/'论文权重.csv').open('w',encoding='utf-8-sig',newline='') as out:
 w=csv.writer(out);w.writerow(['编号','年份','期刊','JIF2025','库内排名','权重','用途'])
 for i,(y,j,v) in sorted(rows.items(),key=lambda a:-a[1][0]):
  rank=1+sum(x>float(v) for x in journals.values()) if v else None
  weights[i]=2**((y-latest)/3)*(2-(rank-1)/max(1,len(journals)-1)) if rank and y>2018 else 0
  w.writerow([i,y,j,v,rank,round(weights[i],5),'待核' if not rank else '历史' if not weights[i] else '研究' if i in research else '综述'])
print(len(journals),sum(bool(v) for v in weights.values()))
ref=Path('ge-lab-writing/references/weighted.md')
lines=['# 当前语料的分章偏好','','来源为 [ShowJCR](https://github.com/hitfyd/ShowJCR) JCR2025-UTF8.csv，第三方转录。同年 JIF 在库内去重期刊降序排名，并列同名次。2018 年及以前或缺指标者只留档。其余权重为 2^((年份−最新年份)/3) × (2−(排名−1)/(期刊数−1))。时间半衰期三年，期刊倍率 1–2。按体裁和章节分别计算，每篇出现一次即计入，分母仅含该章可用论文。','','下列数字是加权覆盖率和命中篇数。只在语义相同的选项间参考，不能推出因果强度。少于三篇不列为偏好。']
with (base/'加权词组.csv').open('w',encoding='utf-8-sig',newline='') as out:
 w=csv.writer(out);w.writerow(['体裁','章节','词组','原始覆盖率','加权覆盖率','有效命中','有效篇数','命中编号'])
 for genre in ['研究','综述']:
  for k,label in names.items():
   ids=[i for i in data if (i in research)==(genre=='研究') and data[i].get(k)]
   pool=[i for i in ids if weights[i]]
   if not pool:continue
   opts=[]
   for t in phrases:
    match=[i for i in ids if re.search(r'(?<![a-z])(?:'+t+r')(?![a-z])',data[i][k],re.I)]
    active=[i for i in match if weights[i]]
    rate=sum(weights[i] for i in active)/sum(weights[i] for i in pool)
    w.writerow([genre,label,t,round(len(match)/len(ids),4),round(rate,4),len(active),len(pool),' '.join(active)])
    if len(active)>=3 and t in 'herein|in this work|this work|we|expected to|however|therefore|thus|in summary|in conclusion|as shown in|for comparison|compared with|compared to|can be attributed to|consistent with|were prepared|was used|schematic illustration|it is worth noting'.split('|'):
     opts.append(f'{t} {rate:.0%}（{len(active)}）')
   lines+=['',f'## {genre} {label}（{len(pool)} 篇）','','、'.join(opts) or '样本不足，只作体裁参考。']
ref.write_text('\n'.join(lines)+'\n','utf8')

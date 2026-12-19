from style_data import *
notes=Path('style_notes.txt').read_text('utf8').splitlines()
assert len(notes)==len(pairs)
cats=dict(论='论证与结构',证='证据与条件',图='图表与图注',词='措辞与术语',排='排版与事务')
ct=collections.defaultdict(collections.Counter)
rows=['# ge老师改稿逐条分析','编号只对应 189 组单独署名样本。R 为原稿档案，P 为段落号。一段有多种修改时按主要作用归类。','|样本|记录|主类|改动及适用边界|\n|---|---|---|---|']
for j,((i,n,b,c),note) in enumerate(zip(pairs,notes),1):
 g=a[int(i)-1][0].split('/')[0]
 ct[g][note[0]]+=1
 rows.append(f'|S{j:03}|[R{i} P{n}](R{i}.md#p{n}--document)|{cats[note[0]]}|{note[2:]}|')
rows[2]='\n'.join(rows[2:])
(p/'逐条分析.md').write_text('\n\n'.join(rows[:3]),'utf8')
for g,v in ct.items():print(g,sum(v.values()),*[v[t] for t in cats])
print(sum(ct.values(),collections.Counter()))
for start,end in [(128,131),(96,98),(140,152),(1,189)]:
 q=[(len(w(b)),len(w(c))) for k,(_,_,b,c) in enumerate(pairs,1) if start<=k<=end and min(len(w(b)),len(w(c)))>=40]
 print(start,len(q),sum(x<y for x,y in q),sum(x>y for x,y in q),sum(x for x,y in q),sum(y for x,y in q))
print('anchors',sum(f'### P{n} · document' not in (p/f'R{i}.md').read_text('utf8') for i,n,b,c in pairs))

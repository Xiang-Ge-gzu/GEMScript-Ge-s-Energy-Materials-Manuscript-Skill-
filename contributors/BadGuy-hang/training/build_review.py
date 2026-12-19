from redlines import *
from urllib.parse import quote
a=json.loads(Path('cache/revs.json').read_text('utf8'))
assert len(a)==205 and a[128][0].endswith('V4th-SI.docx') and a[199][0].endswith('2nd Altenately stacked.docx')
series=[
('正文',[4,0,2,7,8,11,14,26,12,16,18,24]),('SI',[5,1,3,6,9,10,13,27,25]),('投稿信',[15,17,20]),('归档分支',[24,204]),('归档分支',[25,203]),('归档分支',[20,202]),
('正文',[35,34,28,29,30,31,32,33]),('正文',[37,38,39,41,42]),('SI',[36,40,43]),
('正文',[69,96,146,148,150,152,154,157,47,51,53,56,55,58,60,62,64,67,66,86,88,90,93,92,100,103,107,109,112,115,118,121,124,125,127,130,133,136,139,141,143,144,78,80,84,76]),
('SI',[70,97,147,149,151,153,155,158,48,52,54,57,59,61,63,65,68,87,89,91,94,101,104,108,110,113,116,126,129,132,137,140,142,77,81,85]),
('投稿信',[156,46,50,99,160,72]),('回复信',[79,83]),('分支',[100,105]),('分支',[100,106]),('分支',[100,161]),('分支',[101,162]),('分支',[115,123]),('分支',[121,122]),('分支',[136,138]),
('正文',[191,199,170,164,166,173,174,175,178,182]),('SI',[196,201,171,165,172,177,184]),('分支',[164,167]),('分支',[165,169]),('引言改写',[191,197]),('投稿信',[192,200,179]),('亮点',[176,181])]
authors={'ge老师'}
def normalize(w):return 'ge老师' if w in {'Xiang Ge','Ge Xiang','gexiang'} else '学生'
def save(f,lines):f.write_text('\n\n'.join(lines)+'\n','utf8')
def esc(t):return html.escape(t,quote=False).replace('\n','  \n').replace('*',r'\*')
def highlight(old,new):
 tokens=lambda t:re.findall(r"[A-Za-z0-9]+|\s+|[^A-Za-z0-9\s]",t)
 l=tokens(old);r=tokens(new);a=[];b=[]
 for op,i,j,h,k in difflib.SequenceMatcher(None,l,r,autojunk=False).get_opcodes():
  for arr,words in [(a,l[i:j]),(b,r[h:k])]:
   piece=''.join(words)
   if op!='equal' and piece.strip():
    piece=piece[:len(piece)-len(piece.lstrip())]+'**'+esc(piece.strip())+'**'+piece[len(piece.rstrip()):]
   else:piece=esc(piece)
   arr.append(piece)
 return ['**原文**','> '+''.join(a),'**改后**','> '+''.join(b)]
def ident(i):return f'R{i+1:03}'
def link(i):return f'[{ident(i)}]({ident(i)}.md)'
def panel(t):return '> '+esc(t or '〔空〕').replace('\n','\n> ')
groups=collections.defaultdict(list);contents={};by=collections.Counter();types=collections.Counter();first={};teacher=[];allc=[];mix=0;pure=0;high=[];notes=[];gekeys=set()
for i,(name,key,size,r,c) in enumerate(a):
 group=name.split('/')[0];groups[group].append(i)
 p,b,d=json.loads(Path('cache',key+'.rev').read_text('utf8'))
 for row in b+d:row[2]=normalize(row[2])
 contents[i]=[s.strip() for part,_,s,n in p if s.strip() and part=='document']
 doc=['# '+ident(i)+' · '+name.split('/')[-1],f'[目录](目录.md) · 路径 `{name}`',f'原始修订标记 {r} 个，批注 {c} 条。']
 if ' / ' not in name:doc+=['[打开原稿](../revision%20process/'+quote(name)+')']
 if key in first:doc+=['与 '+link(first[key])+' 文件完全相同。']
 first.setdefault(key,i)
 if i in [131,198]:doc+=['源文件为 0 字节，无可提取内容。']
 if i==188:doc+=['此简历只含图片。']
 if i in [128,194,195]:doc+=['参考件，未纳入当前论文的版本对比。']
 if i in [95,111,114,117,119,120,134,135,145]:notes+=['## '+link(i)+' '+name.split('/')[-1],*map(esc,contents[i])]
 if c:
  doc+=['## 批注与对应文字']
  for n,cid,who,date,v,q in d:
   block=[f'### {link(i)} · P{n} · 批注 {cid} · {who} {date}',panel(q or (p[n-1][2] if n else '无锚点')),'**批注** '+esc(v)]
   doc+=block;allc+=block
 entries=collections.defaultdict(list)
 for n,t,who,date,cid,v,part in b:
  entries[n].append((t,who,date,cid,v,part));by[who]+=1;types[t]+=1
 if b:doc+=['## 修订前后与逐项记录']
 for n,ed in entries.items():
  part,old,new,_=p[n-1] if n else ('结构','','',0)
  lines=[f'### P{n} · {part}']
  if old!=new:lines+=['**原文**',panel(old),'**改后**',panel(new)]
  elif new:lines+=['**上下文**',panel(new)]
  for t,who,date,cid,v,part in ed:
   lines+=['- '+labels.get(t,t)+' · '+who+' · '+date+' · '+part+' #'+cid+'　'+esc(json.dumps(v,ensure_ascii=False))]
  doc+=lines
  ids={e[1] for e in ed if e[0] in ['ins','del','moveFrom','moveTo']}
  if old!=new and ids&authors and (old,new,tuple(sorted(ids))) not in gekeys:
   gekeys.add((old,new,tuple(sorted(ids))))
   mixed=bool(ids-authors);mix+=mixed;pure+=not mixed
   teacher+=['## '+link(i)+' · P'+str(n)+' · '+('师生均有修改' if mixed else '单人修改')+' · '+', '.join(sorted(ids)),*highlight(old,new)]
 if contents[i] or p:doc+=['## 修订后文本']
 last=''
 for part,old,new,n in p:
  if not new.strip() or part=='comments':continue
  if last!=part:doc+=['### '+part];last=part
  doc+=[f'**P{n}** '+esc(new)]
 save(out/(ident(i)+'.md'),doc)
save(out/'署名修订.md',['# ge老师修订段落',f'加粗部分为自动对齐的差异词，具体操作以逐项记录为准。按修改前后文本和署名集合去重。仅ge老师修改 {pure} 段，师生均有修改 {mix} 段。三个已确认的账号统一标为 ge老师，其他账号按项目约定归为学生，不代表真实身份。师生均有修改段落请查看逐项记录确认每处改动的作者。']+teacher)
save(out/'批注.md',['# 批注汇总','引用块为批注选区，没有选区时展示所在段。']+allc)
save(out/'讨论纪要.md',['# 独立修改记录与讨论纪要']+notes)
idx=['# 论文批改档案','[ge老师修订段落](署名修订.md) · [全部批注](批注.md) · [版本差异](版本差异.md) · [讨论纪要](讨论纪要.md) · [压缩包核对](压缩包核对.md)',
f'202 个散放 Word 文件（含 2 个零字节空文件），另有 3 个压缩包内不同副本。共 {sum(bool(x[3] or x[4]) for x in a)} 个文件带修订或批注。逐文件统计包含跨版本继承记录，同一次编辑可能被记录多次。',
'P 为提取段落序号。修订前后仅还原文字层，段落分合、图片、嵌入公式、格式及表格版式以原稿为准。旧 DOC 由 WPS 转为副本，可能拆分标记。独立简历、模板、审稿意见和其他论文的参考稿不用于推断个人习惯。',
'## 修订标记统计','，'.join(labels.get(k,k)+' '+str(v) for k,v in types.items())+'。另有 '+str(sum(x[4] for x in a))+' 条批注。','统一署名后按修订标记统计。'+'，'.join(k+' '+str(v) for k,v in by.most_common())]
diff=['# 版本差异','按日期、稿号和文件夹推定比较顺序。平行分支、未标日期和投稿副本仅供对照。比较修订后非空段落，忽略段首尾空白。差异不归因于某位作者。']
ordered=[]
for typ,seq in series:
 ordered+=seq
 for x,y in zip(seq,seq[1:]):
  assert a[x][0].split('/')[0]==a[y][0].split('/')[0]
  l=contents[x];m=contents[y];title=typ+' · '+ident(x)+' → '+ident(y)
  delta=['# '+title,link(x)+' → '+link(y)+' · [返回版本差异](版本差异.md)']
  for op,u,v,h,j in difflib.SequenceMatcher(None,l,m,autojunk=False).get_opcodes():
   if op=='equal':continue
   delta+=['## '+{'replace':'替换','delete':'去除','insert':'新增'}[op]+f' · 原稿第 {u+1} 段起 {v-u} 段，后稿第 {h+1} 段起 {j-h} 段']
   if v>u:delta+=['**前**',*map(panel,l[u:v])]
   if j>h:delta+=['**后**',*map(panel,m[h:j])]
  if len(delta)==2:diff.append(title+' · 文本相同');continue
  fn=f'D{ident(x)}-{ident(y)}.md';save(out/fn,delta);diff.append('['+title+']('+fn+') · '+a[y][0].split('/')[0])
for g,ii in groups.items():
 idx+=['## '+g,'|档案|源文件|修订|批注|\n|---|---|---:|---:|\n'+'\n'.join(f'|{link(i)}|{a[i][0].split("/",1)[1]}|{a[i][3]}|{a[i][4]}|' for i in dict.fromkeys([j for j in ordered if j in ii]+ii))]
save(out/'目录.md',idx);save(out/'版本差异.md',diff)
print(pure,mix,len(diff)-2,len(list(out.glob('DR*.md'))))

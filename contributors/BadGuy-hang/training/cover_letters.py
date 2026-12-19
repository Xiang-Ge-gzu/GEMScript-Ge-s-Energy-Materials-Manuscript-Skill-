from redlines import *
from zipfile import ZipFile,ZIP_DEFLATED
dest=Path('写作语料/投稿信');dest.mkdir(exist_ok=True)
a=json.loads(Path('cache/revs.json').read_text('utf8'))
extra={}
for f in sorted((dest/'新增原件').glob('*.docx')):
 k=hashb(f.read_bytes());ps,bs,ds=parse(f)
 extra[len(a)+1]='CL_'+f.stem
 a.append([f.stem.split('_')[0]+'/Cover Letter.docx',k,0,len(bs),len(ds)])
 Path('cache',k+'.rev').write_text(json.dumps([ps,bs,ds],ensure_ascii=False),'utf8')
 lines=['# '+f.stem,'[原件](../写作语料/投稿信/新增原件/'+f.name+')','## 修订后正文']+[s for part,o,s,n in ps if part=='document' and s.strip()]+['## 逐项修订']
 for n,t,who,date,cid,v,part in bs:
  role='ge老师' if who in ['Xiang Ge','Ge Xiang','gexiang'] else '学生'
  lines.append(f'- P{n} · {role} · {date} · {labels.get(t,t)} · {v}')
 for n,cid,who,date,v,q in ds:lines.append(f'批注 {cid} · P{n} · {q} → {v}')
 (Path('批改记录')/(extra[len(a)]+'.md')).write_text(chr(10).join(chr(10)+x for x in lines),'utf8')
seen={};rows=[];edits=[];samples=[];count=0
for j,(name,key,size,r,c) in enumerate(a,1):
 if 'cover' not in name.lower():continue
 id=extra.get(j,f'R{j:03}')
 p,b,d=json.loads(Path('cache',key+'.rev').read_text('utf8'))
 role='返修信' if j==73 else '参考信' if j in [45,194] else '初投稿或草稿'
 text='\n\n'.join(s.strip() for part,o,s,n in p if part=='document' and s.strip())
 sig=' '.join(text.split())
 link=f'[{id}](../../批改记录/{id}.md)'
 assert Path('批改记录',id+'.md').exists()
 rows.append(f'|{link}|{name.split("/")[0]}|{role}|{r}|{seen.get(sig,"—")}|')
 if sig not in seen:samples.append('## '+id+' · '+role+'\n\n'+text)
 seen.setdefault(sig,id)
 for part,o,s,n in p:
  if part=='document' and o!=s and any(t[0]==n and t[2] in {'Xiang Ge','Ge Xiang','gexiang'} for t in b):
   edits.append(f'## {link} · P{n} · ge老师\n\n**原文**\n\n{o}\n\n**改后**\n\n{s}');count+=1
def save(n,s):(dest/n).write_text(s,'utf8')
save('索引.md',f'# 投稿信档案\n\n共 {len(rows)} 份版本，按修订后正文忽略空白得到 {len(seen)} 份不同文本。点击编号查看原始记录。重复项保留修订出处。参考信与未署名稿只用于观察结构。原稿可能包含联系方式和未确认声明，仅供组内核对。\n\n[老师改稿](改稿对照.md) · [版本汇编](版本汇编.md) · [写作规则](../../ge-lab-writing/references/cover-letter.md)\n\n|档案|所在目录|用途|修订标记|文字同稿|\n|---|---|---|---:|---|\n'+'\n'.join(rows))
save('改稿对照.md','# 投稿信改稿对照\n\n仅摘录老师直接修改的文字段落。格式修订见各档案。与首批 189 组重合的样本不重复计数。\n\n'+'\n\n'.join(edits))
save('版本汇编.md','# 投稿信修订后视图\n\n以下为内部原始样本，含草稿与编辑提示。不得直接复用联系方式、投稿声明或编辑姓名。\n\n'+'\n\n'.join(samples))
print(len(rows),len(seen),count)

from collect import *
from zipfile import ZipFile, ZIP_DEFLATED
import csv
idx=P/'目录.md'
s=idx.read_text('utf8')
out=['# 论文 DOI 与下载清单','','G 为 GZU，B 为 Before GZU，N 为补录论文。网站重复使用 [23]，G24 对应 Yang，G23 对应 Guo，G25 对应网站 [24]。年份采用 Crossref 首次发表年份。点击 DOI 打开原文入口。','','|编号|第一作者|年份|DOI|正式 PDF|SI 文本|','|---|---|---|---|---|---|']
missing=[];all_doi=[];files=[];tab=[]
for i in sorted(titles,key=lambda i:'NGB'.index(i[0])):
 d=D[i];m=meta(i);y=m['published']['date-parts'][0][0];author=m['author'][0]['family'];p=P/i
 si=i+'_'+author+'_'+str(y)+'_'+d.replace('/','_')+'_SI'
 draft=(p/'作者稿来源.txt').exists()
 if draft:si=si[:-3]+'_Author_SI'
 for ext in ['pdf','docx','md']:
  f=p/('SI.'+ext);target=p/(si+'.'+ext)
  if f.exists():
   if ext=='md':f.write_text(f.read_text('utf8').replace('(SI.', '('+si+'.'),'utf8')
   if target.exists():assert target.read_bytes()==f.read_bytes()
   else:f.rename(target)
  if target.exists():files.append(target)
 s=s.replace(i+'/SI.md',i+'/'+si+'.md')
 have=(p/(si+'.md')).exists()
 status={'G02':'已收录','G17':'已收录','G11':'待补（有预印本）','G15':'待补（有网页段落）'}.get(i,'待补')
 if (p/'inbox.pdf').exists():status='待补（已有作者稿或校样）' if i in ['G08','G12','G15','G18','B03'] else '本地已收录'
 if (p/'inbox.docx').exists():status='待补（已有 Word 修订稿）'
 if status.startswith('待补'):missing.append(d)
 # if status!='已收录':missing.append(d)
 all_doi.append(d)
 link=f'[已收录]({i}/{si}.md)' if have else '未取得'
 if draft:link=link.replace('已收录','作者稿')
 out.append(f'|[{i}]({i}/meta.md)|{author}|{y}|[{d}](https://doi.org/{d})|{status}|{link}|')
 tab.append([i,author,y,m['title'][0],d,'https://doi.org/'+d,status,si if have else '未取得'])
idx.write_text(s,'utf8')
(P/'DOI汇总.md').write_text('\n'.join(out),'utf8')
for n,l in [('待补正式原文',missing),('全部',all_doi)]:
 (P/(n+'DOI.txt')).write_text('\n'.join(l)+'\n','utf8')
with (P/'论文下载清单.csv').open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['编号','第一作者','年份','标题','DOI','链接','正式PDF','SI文件名']);w.writerows(tab)
with ZipFile(P/'SI原件与Markdown.zip','w',ZIP_DEFLATED) as z:
 for f in files:z.write(f,f.name)
with ZipFile(P/'SI原件与Markdown.zip') as z:assert not z.testzip()
for f in [idx,P/'DOI汇总.md',*files]:
 if f.suffix=='.md':
  for u in re.findall(r'\]\(([^)]+)\)',f.read_text('utf8')):
   if not u.startswith('http'):assert (f.parent/u).exists(),u
print(len(set(all_doi)),len(missing),len(files))



(P/'待补SI_DOI.txt').write_text(''.join(d+'\n' for i,d in D.items() if not list((P/i).glob('*_SI.md'))),'utf8')

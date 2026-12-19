from inspect_inbox import *
import shutil
for i,f in local.items():
 p=P/i
 m=meta(i)
 stem=f"{i}_{m['author'][0]['family']}_{m['published']['date-parts'][0][0]}_{D[i].replace('/','_')}_Author_SI"
 dest=p/(stem+'.docx')
 if not dest.exists():shutil.copyfile(f,dest)
 assert dest.read_bytes()==f.read_bytes()
 (p/'作者稿来源.txt').write_text(str(f),'utf8')
for i,f in inbox():
 dest=P/i/'inbox.pdf'
 if not dest.exists():shutil.copyfile(f,dest)
import extract_papers
from paper_library import publish
publish()
report=['# SI 核对记录','','作者稿来自项目修订记录，未确认与出版附件完全一致。正文线索只用于定位，未检出不代表没有 SI。页码按本地 PDF 顺序。','','|编号|论文入口|SI 版本|正文线索|','|---|---|---|---|']
for i in sorted(D):
 p=P/i;f=next(p.glob('*_SI.md'),None)
 label='作者稿' if (p/'作者稿来源.txt').exists() else '公开存档'
 clue='Word 作者稿' if (p/'inbox.docx').exists() else '暂无可检索正文'
 if i=='G13':clue='[期刊正文首页注明有 ESI](https://pubs.rsc.org/en/content/articlepdf/2023/ya/d3ya00390f)'
 source=p/'inbox.pdf' if (p/'inbox.pdf').exists() else p/'main.pdf'
 if source.exists():
  with pdf.open(source) as doc:
   matches=[str(pg.number+1) for pg in doc if re.search(r'supplement(?:ary|al)\s+(?:data|material|information)|supporting\s+information|electronic supplementary|\b(?:Fig(?:ure)?\.?|Table)\s*S\d+',pg.get_text(),re.I)]
   clue='第 '+', '.join(matches)+' 页' if matches else '未检出明确标记'
 state=f'[{label}]({i}/{f.name})' if f else '待核查'
 report.append(f'|{i}|[{D[i]}](https://doi.org/{D[i]})|{state}|{clue}|')
(P/'SI核对记录.md').write_text('\n'.join(report),'utf8')

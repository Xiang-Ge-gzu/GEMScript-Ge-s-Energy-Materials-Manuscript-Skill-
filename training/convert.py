from collect import *
import pymupdf as pdf,zipfile,xml.etree.ElementTree as ET
from bs4 import BeautifulSoup
def flat(s):return ' '.join(s.split())
def clean(s):return flat(BeautifulSoup(s,'html.parser').get_text())
def extract(f):
 if f.suffix=='.docx':
  root=ET.fromstring(zipfile.ZipFile(f).read('word/document.xml'))
  return '\n\n'.join(''.join(t.text or '' for t in p.iterfind('.//{*}t')) for p in root.iterfind('.//{*}p'))
 if f.suffix=='.html':
  s=BeautifulSoup(f.read_bytes(),'html.parser')
  return clean(str(s.find('b',string='Abstract').parent))[:2000].split('Keywords')[0]+'\n\n'+'\n\n'.join(flat(p.get_text()) for p in s.select('p.Ident-First-Line'))
 out=[]
 with pdf.open(f) as doc:
  for n,page in enumerate(doc):
   out.append('## Page '+str(n+1))
   for b in page.get_text('blocks',flags=pdf.TEXT_DEHYPHENATE|pdf.TEXT_MEDIABOX_CLIP):
    if b[6]==0:out.append(flat(b[4]))
 return '\n\n'.join(out)
rows=['# 葛翔课题组论文库','','[成果页](https://www.x-mol.com/groups/Ge_Xiang/publications) · [ORCID](https://orcid.org/0000-0001-7932-5606)','','B 为 Before GZU，G 为网站 GZU 顺序编号，N 为补录（N01、N02 来自 ORCID，N03 为用户补充）。题录与摘要不计入全文。缺表示未取得，不能据此判断是否存在 SI。PDF 按页提取，图像、公式、双栏顺序及表格请对照原件。','','|编号|网站号|题名与题录|正文|补充文本|','|---|---|---|---|---|']
assert len(set(D.values()))==39
for i in titles:
 p=P/i;p.mkdir(exist_ok=True)
 m=meta(i);title=clean(m['title'][0]);doi=D[i]
 head=f'# {title}\n\n[DOI {doi}](https://doi.org/{doi})\n\n'
 oa=json.loads((C/(i+'open')).read_bytes()) if (C/(i+'open')).exists() else {}
 inv=oa.get('abstract_inverted_index') or {}
 abstract=' '.join(w for j,w in sorted((n,w) for w,v in inv.items() for n in v)) or clean(m.get('abstract',''))
 card=head+m['container-title'][0]+' · '+str(m['published']['date-parts'][0][0])+'\n\n'+', '.join(a.get('given','')+' '+a.get('family','') for a in m.get('author',[]))
 if abstract:card+='\n\n## 摘要或题录短述\n\n'+abstract
 (p/'meta.md').write_text(card,'utf8')
 links=[]
 for k in ['main','SI']:
  f=next((p/(k+e) for e in ['.pdf','.docx'] if (p/(k+e)).exists()),None)
  if k=='main' and (p/'inbox.pdf').exists():f=p/'inbox.pdf'
  if not f and k=='SI':f=next((a for a in p.glob('*_SI.*') if a.suffix in ['.docx','.pdf']),None)
  if not f and i=='G15' and k=='main':f=p/'web.html'
  if not f:links.append('缺');continue
  body=re.sub(r'\n{3,}', '\n\n',extract(f));assert len(body)>500,(i,k)
  label='SI' if k=='SI' else ('预印本' if i=='G11' else '网页段落' if f.suffix=='.html' else '全文')
  if f.name=='inbox.pdf':label='作者稿或校样' if i in ['G08','G12','G15','G18','B03'] else '本地全文'
  if '_Author_SI' in f.name:label='SI 作者稿（非出版核定版）'
  src=p/'SI.url' if k=='SI' else f.with_suffix('.url')
  url=src.read_text() if src.exists() else 'https://doi.org/'+doi
  if '_Author_SI' in f.name:url='作者稿来源.txt'
  if k=='SI':k=f.stem
  (p/(k+'.md')).write_text(head+f'{label} · [原件]({f.name}) · [来源]({url})\n\n'+body,'utf8')
  links.append(f'[{label}]({i}/{k}.md)')
 num=int(i[1:]);no='—' if i.startswith('N') else str(num-1 if num>=24 else num)
 rows.append(f'|{i}|{no}|[{title}]({i}/meta.md)|'+ '|'.join(links)+'|')
(P/'目录.md').write_text('\n'.join(rows),'utf8')

import index_library

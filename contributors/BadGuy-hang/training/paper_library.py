"""Publish layout Markdown only after checking each source page. Run after extract_papers.py."""
from collect import *
import pymupdf as pdf,collections,unicodedata,hashlib,shutil,zipfile
def words(t):
 t=unicodedata.normalize('NFKC',t)
 return re.findall('[a-z]{3,}',re.sub(r'<[^>\n]{1,12}>','',t.lower()))
def count(t):return collections.Counter(words(t))
def clean(t):
 t=re.sub(r'(?im)^[ \t]*(?:\*\*)?<==.*?==>(?:\*\*)?[ \t]*$','',t)
 t=re.sub(r'(?m)(?<=\S) {4,}(?=\S)','  ',t)
 t=re.sub(r'(?m)^#{1,6}\s+([*_\d. \t]*(?:introduction|results(?: and discussion[s]?)?|discussion|conclusions?|references|experimental(?: section)?|abstract|materials and methods)[*_ \t]*)$',r'## \1',t,flags=re.I)
 return re.sub(r'\n{3,}','\n\n','\n'.join(x.rstrip() for x in t.splitlines())).strip()
def publish():
 old=C/'old-markdown';old.mkdir(exist_ok=True)
 idx=['# 葛翔课题组论文正文','','[新资料入口](../未参与训练/清单.md) · [分章语料](../写作语料/索引.md) · [批改记录](../批改记录/目录.md) · [投稿信](../写作语料/投稿信/索引.md) · **点击英文题名阅读正文** · [核验记录](正文核验.md) · [DOI 和题录](DOI汇总.md) · [缺正文 DOI](缺正文DOI.txt)','','B 为 Before GZU，G 为 GZU，N 为新增论文。作者稿和校样保留原版本。页号对应 PDF 文件顺序。','','|编号|论文正文|原件|SI|','|---|---|---|---|']
 log=['# 正文核验','','逐页对照 PDF 文本层和 Markdown，统计至少 3 个英文字母的词，含引文。覆盖率按逐页重复词频交集计算，不能验证语序和专业符号。若某页明显漏字，改用该页 PDF 文本块。图表、双栏衔接、上标和公式请对照原件。','','|正文|页数|英文词数|词覆盖率|回退页|少于 25 词页|','|---|---:|---:|---:|---|---|']
 missing=[];pack=[];total=0;stats=[]
 for i in titles:
  p=P/i;f=p/'inbox.pdf'
  if not f.exists():f=p/'main.pdf'
  card=p/'meta.md'
  title=card.read_text('utf8').splitlines()[0][2:]
  si=next(p.glob('*_SI.md'),None)
  slink=f'[{"作者稿" if "Author" in si.name else "SI"}]({i}/{si.name})' if si else '—'
  if not f.exists() and (p/'inbox.docx').exists():
   idx.append(f'|{i}|[{title}]({i}/main.md)|[Word 修订稿]({i}/inbox.docx)|{slink}|')
   continue
  if not f.exists():
   idx.append(f'|{i}|{title} · [题录]({i}/meta.md)|待补|{slink}|')
   missing.append(D[i]);continue
  cache=C/(i+'.layout.json')
  assert cache.exists(),i
  stamp=cache.with_suffix('.sha256')
  digest=hashlib.sha256(f.read_bytes()).hexdigest()
  if stamp.exists():assert stamp.read_text()==digest,i
  else:stamp.write_text(digest)
  pages=json.loads(cache.read_bytes());out=[];hits=allw=0;fallback=[];short=[]
  with pdf.open(f) as doc:
   assert len(doc)==len(pages)
   for n,(pg,layout) in enumerate(zip(doc,pages),1):
    raw='\n\n'.join(' '.join(b[4].split()) for b in pg.get_text('blocks',flags=pdf.TEXT_DEHYPHENATE|pdf.TEXT_MEDIABOX_CLIP) if b[6]==0)
    t=clean(layout);a=count(raw);b=count(t);lost=a-b
    if not t or (lost.total()>max(18,a.total()*.14)):
     fallback.append(str(n));t=raw or '〔此页无可提取文字，请查阅 PDF〕';b=count(t)
    hits+=(a&b).total();allw+=a.total()
    if b.total()<25:short.append(str(n))
    out.append(f'<!-- Page {n} -->\n\n'+t)
  text='\n\n'.join(out);nw=len(words(text))
  assert nw>1200 and len(re.findall(r'<!-- Page \d+ -->',text))==len(pages),i
  version='作者稿或校样' if i in ['G08','G12','G15','G18','B03'] else '本地 PDF'
  md=p/'main.md'
  if md.exists() and not (old/(i+'.md')).exists():shutil.copyfile(md,old/(i+'.md'))
  extra=' · [图文版](图文版.md)' if (p/'图文版.md').exists() else ''
  head=f'# {title}\n\n{version} · [原件]({f.name}) · [DOI {D[i]}](https://doi.org/{D[i]}) · [返回目录](../目录.md){extra}\n\n'
  md.write_text(head+text+'\n','utf8')
  line='**[阅读论文正文](main.md)**'
  s=card.read_text('utf8')
  if line not in s:card.write_text(s.replace('\n\n','\n\n'+line+'\n\n',1),'utf8')
  idx.append(f'|{i}|[{title}]({i}/main.md)|[{version}]({i}/{f.name})|{slink}|')
  log.append(f'|[{i}]({i}/main.md)|{len(pages)}|{nw}|{hits/allw:.1%}|{", ".join(fallback) or "—"}|{", ".join(short) or "—"}|')
  total+=len(pages);stats.append((i,nw,hits/allw,fallback,short))
  pack.append((i,text,title))
 (P/'目录.md').write_text('\n'.join(idx),'utf8')
 (P/'正文核验.md').write_text('\n'.join(log),'utf8')
 (P/'缺正文DOI.txt').write_text('\n'.join(missing)+('\n' if missing else ''),'utf8')
 with zipfile.ZipFile(P/'论文正文Markdown.zip','w',zipfile.ZIP_DEFLATED) as z:
  for i,t,title in pack:z.writestr(i+'_'+D[i].replace('/','_')+'.md',f'# {title}\n\nDOI {D[i]}\n\n'+t)
 with zipfile.ZipFile(P/'论文正文Markdown.zip') as z:assert not z.testzip() and len(z.namelist())==len(pack)
 print(len(pack),total,min(x[1] for x in stats),min(x[2] for x in stats),[(x[0],x[3],x[4]) for x in stats if x[3] or x[4]],flush=True)
 import index_library
if __name__=='__main__':publish()

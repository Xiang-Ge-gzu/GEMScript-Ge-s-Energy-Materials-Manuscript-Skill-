from revdata import *
import json
labels={'ins':'插入','del':'删除','moveFrom':'移出','moveTo':'移入','rPrChange':'字符格式','pPrChange':'段落格式','sectPrChange':'分节格式','tblPrChange':'表格格式','trPrChange':'行格式','tcPrChange':'单元格格式','comment':'批注'}
def prop(e):
 return ' '.join(tag(x)+'('+','.join(k.split('}')[-1]+'='+v for k,v in x.attrib.items())+')' for x in e.iter() if x!=e and not tag(x).endswith('Change'))
def txt(x):
 t=tag(x)
 if t in ['t','delText']:return x.text or ''
 if t=='sym':return '[符号'+attr(x,'char')+']'
 return {'tab':'\t','br':'\n','cr':'\n','noBreakHyphen':'‑','drawing':'〔图〕','object':'〔对象〕','pict':'〔图〕','footnoteReference':'〔脚注'+attr(x,'id')+'〕'}.get(t,'')
def parse(f):
 z=zipfile.ZipFile(f);records=[];paras=[];anchors={};quotes=collections.defaultdict(list);active=set();comments=[];audit=0
 for part in sorted(z.namelist(),key=lambda x:x!='word/document.xml'):
  if not part.startswith('word/') or not part.endswith('.xml') or part.startswith('word/embeddings/'):continue
  data=z.read(part)
  if not (re.match('word/(document|header[0-9]+|footer[0-9]+|footnotes|endnotes|comments).xml$',part) or b':author=' in data):continue
  root=E.fromstring(data);short=Path(part).stem
  audit+=sum(W+'author' in e.attrib for e in root.iter())
  current=[None];active.clear()
  def walk(e,old=True,new=True,parent=None):
   t=tag(e);cid=attr(e,'id');prior=current[0]
   if t=='p':
    current[0]=[short,[],[]];paras.append(current[0])
    current[0].append(len(paras))
   p=current[0];num=p[3] if p else 0
   if t in ('commentRangeStart','commentReference'):
    anchors.setdefault(cid,num)
    if t=='commentRangeStart':active.add(cid)
   if t=='commentRangeEnd':active.discard(cid)
   if W+'author' in e.attrib:
    by=attr(e,'author') or '未署名';date=attr(e,'date')
    value=''.join(txt(x) for x in e.iter())
    if t.endswith('Change'):
     value=prop(e)+' → '+' '.join(tag(x)+' '+str({a.split('}')[-1]:v for a,v in x.attrib.items()})+' '+prop(x) for x in parent if not tag(x).endswith('Change'))
    if not value:value=''.join(x.text or '' for x in e.iter() if tag(x) in ['instrText','delInstrText']) or '〔'+tag(parent)+' / '+t+'〕'
    if t=='comment':
     value='\n'.join(''.join(txt(x) for x in q.iter()) for q in e.iter(W+'p'))
     comments.append([cid,by,date,value])
    else:records.append([num,t,by,date,cid,value,short])
   if t in ['ins','moveTo']:old=False
   if t in ['del','moveFrom']:new=False
   v=txt(e)
   if v and p:
    if old:p[1].append(v)
    if new:p[2].append(v)
    for c in active:quotes[c].append(v)
   for child in e:walk(child,old,new,e)
   current[0]=prior
  walk(root)
 assert audit==len(records)+len(comments)
 return [[[q,''.join(a),''.join(b),n] for q,a,b,n in paras],records,[[anchors.get(c,0),c,by,d,v,''.join(quotes[c])] for c,by,d,v in comments]]
if __name__=='__main__':
 docs,ar=collect()
 (out/'压缩包核对.md').write_text('# 压缩包内 Word 稿件\n\n'+'\n'.join(ar),'utf8')
 inventory=[]
 for name,f,k in docs:
  path=Path('cache',k+'.rev')
  if not path.exists():path.write_text(json.dumps(parse(f) if f.stat().st_size else [[],[],[]],ensure_ascii=False),'utf8')
  a,b,c=json.loads(path.read_text('utf8'))
  inventory.append([name,k,sum(len(x[2]) for x in a if x[0]=='document'),len(b),len(c)])
 Path('cache/revs.json').write_text(json.dumps(inventory,ensure_ascii=False),'utf8')
 print(len(docs),sum(x[3] for x in inventory),sum(x[4] for x in inventory))

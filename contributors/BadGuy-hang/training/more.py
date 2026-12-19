from collect import *
import hashlib
def more(i):
 p=P/i
 if i=='G17':
  base='https://pmc-oa-opendata.s3.amazonaws.com/'
  r=requests.get(base+'?list-type=2&prefix=PMC11304273.1/',timeout=20)
  files=re.findall('<Key>(.*?)</Key>',r.text);print(files,flush=True)
  for a in files:
   if a.endswith('.pdf') and 'PMC11304273.1.pdf' not in a:
    b=get(base+a,'pmcsi')
    if b.startswith(b'%PDF'):(p/'SI.pdf').write_bytes(b);(p/'SI.url').write_text(base+a)
 if (C/(i+'info')).exists() and not (p/'SI.pdf').exists():
  a=json.loads((C/(i+'info')).read_bytes())['files'][0]
  for u in [a['download_url'],'https://figshare.com/ndownloader/files/'+str(a['id']),'https://acs.figshare.com/doi/suppl/'+D[i]]:
   try:
    r=requests.get(u,timeout=15);print(i,r.status_code,len(r.content),r.url[:65],flush=True)
    if hashlib.md5(r.content).hexdigest()==a['computed_md5']:
     (p/'SI.pdf').write_bytes(r.content);(p/'SI.url').write_text(u);break
   except:pass
 try:
  r=requests.get('https://api.openalex.org/works/https://doi.org/'+D[i],timeout=10)
  if r.ok:
   data=r.json();(C/(i+'open')).write_bytes(r.content)
   for l in data['locations']:
    u=l.get('pdf_url')
    if u and u.startswith('https://') and not (p/'main.pdf').exists():
     print(i,u,flush=True)
     b=get(u,i+'openpdf'+str(sum(u.encode())))
     if b.startswith(b'%PDF'):(p/'main.pdf').write_bytes(b);(p/'main.url').write_text(u)
 except:pass
run(more,sorted(titles,key=lambda i:i!='G17'),4)

from collect import *
def extra(i):
 p=P/i;p.mkdir(exist_ok=True)
 def grab(u,k,fmt='pdf'):
  f=p/(k+'.'+fmt)
  if f.exists():return
  b=get(u,i+'x'+str(sum(u.encode())))
  print(i,len(b),b[:25],flush=True)
  if b.startswith((b'%PDF',b'PK')) or (fmt=='html' and len(b)>40000):
   f.write_bytes(b);(p/(k+'.url')).write_text(u)
 if i in ('G02','G17'):
  pm='PMC8992278' if i=='G02' else 'PMC11304273'
  base='https://pmc-oa-opendata.s3.amazonaws.com/'+pm+'.1/'
  grab(base+pm+'.1.pdf','main')
  grab(base+('ao2c00742_si_001.pdf' if i=='G02' else 'ADVS-11-2401635-s001.pdf'),'SI')
  grab('https://pmc.ncbi.nlm.nih.gov/articles/'+pm+'/','web','html')
 if i=='G15':grab('https://html.rhhz.net/zghxkb/202505103.htm','web','html')
 if (C/(i+'info')).exists():
  for a in json.loads((C/(i+'info')).read_bytes())['files']:
   grab('https://acs.figshare.com/ndownloader/files/'+str(a['id']),'SI')
   grab('https://api.figshare.com/v2/file/download/'+str(a['id']),'SI')
 d=D[i];x=d.split('/')[1]
 if '1039/' in d:
  grab(f'https://www.rsc.org/suppdata/{x[:2]}/{x[2:4]}/{x}/{x}1.pdf'.replace('www.rsc.org','www.rsc.org').replace('/suppdata/','/suppdata/').replace(x+'1.pdf',x+'1.pdf')+'?download=1','SI')
  grab(f'https://pubs.rsc.org/en/content/articlehtml/20{meta(i).get("published",{}).get("date-parts",[[2015]])[0][0]%100:02d}/{x[2:4]}/{x}','web','html')
 if '1016/' in d and i in ('B05','B06','B08','N01','G03'):
  work(i)
run(extra,titles,5)

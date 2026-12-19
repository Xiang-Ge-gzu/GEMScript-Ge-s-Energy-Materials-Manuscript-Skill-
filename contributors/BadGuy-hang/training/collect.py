from fetch import *
import time
groups=(C/'orcid').read_text('utf8').split('<activities:group>')[1:]
D={}
for j,g in enumerate(groups):
 t=re.findall('<common:title>(.*?)</common:title>',g)[0]
 ds=re.findall(r'<common:external-id-value>(10\..*?)</common:external-id-value>',g)
 if j<2:titles['N0'+str(j+1)]=t
 for i,v in titles.items():
  if ds and v.lower()[:20]==t.lower()[:20]:D.setdefault(i,ds[0].lower())
titles['N03']='Asymmetric self-discharge in cathode vs. anode of supercapacitor unveiled by conjugatedly configured device'
D.update(G15='10.1016/j.cclet.2024.109726',G18='10.1016/j.cej.2024.158996',G08='10.1002/adma.202206797',G24='10.1002/anie.202521038')
def meta(i):
 f=C/(i+'.json')
 if not f.exists():f=C/(i+'.doi')
 if i in ['G24','G15','G18']:f=C/(i+'.correct')
 if f.exists():
  d=json.loads(f.read_bytes())['message']
  return d['items'][0] if 'items' in d else d
 return {}
for i in titles:
 if meta(i):D[i]=meta(i)['DOI']
def work(i):
 if not meta(i):
  if i in D:get('https://api.crossref.org/works/'+D[i],i+('.correct' if i in ['G24','G15','G18'] else '.doi'))
  else:cr(i)
 if meta(i):D[i]=meta(i)['DOI']
 if i not in D:return
 d=D[i];x=d.split('/')[1];p=P/i;p.mkdir(exist_ok=True)
 def save(k,u):
  f=p/(k+'.pdf')
  if f.exists():return
  b=get(u,i+k+str(sum(u.encode())))
  if b.startswith(b'PK'):f=f.with_suffix('.docx')
  if b.startswith(b'PK') or b'%PDF-' in b[:50]:
   f.write_bytes(b);(p/(k+'.url')).write_text(u);print('OK',i,k,flush=True)
 if '1016/' in d:
  for pii in meta(i).get('alternative-id',[])[:1]:
   save('SI','https://ars.els-cdn.com/content/image/1-s2.0-'+pii+'-mmc1.pdf')
   save('SI','https://ars.els-cdn.com/content/image/1-s2.0-'+pii+'-mmc1.docx')
   save('main','https://www.sciencedirect.com/science/article/pii/'+pii+'/pdfft?isDTMRedir=true&download=true')
 if '1039/' in d:
  save('SI',f'https://www.rsc.org/suppdata/{x[:2]}/{x[2:4]}/{x}/{x}1.pdf')
  save('main',f'https://pubs.rsc.org/en/content/articlepdf/20{meta(i).get("published",{}).get("date-parts",[[2015]])[0][0]%100:02d}/{x[2:4]}/{x}')
 if '1021/' in d:
  b=get('https://api.figshare.com/v2/articles?doi='+d+'.s001',i+'fig')
  if b and json.loads(b):
   q=json.loads(b)[0]['url'];info=json.loads(get(q,i+'info') or '{}')
   for a in info.get('files',[]):save('SI',a['download_url'])
  save('main','https://pubs.acs.org/doi/pdf/'+d)
 if '1002/' in d:
  code,num=x.split('.');code={'anie':'anie','advs':'advs','adma':'adma','cssc':'cssc'}.get(code,code)
  save('SI',f'https://onlinelibrary.wiley.com/doi/suppl/{d}/supinfo/{code}{num}-sup-0001.pdf')
  save('main','https://onlinelibrary.wiley.com/doi/pdfdirect/'+d)
 if '1007/' in d:save('main','https://link.springer.com/content/pdf/'+d+'.pdf')
 if i not in ['G02','G17','G24']:return
 b=get('https://www.ebi.ac.uk/europepmc/webservices/rest/search',i+'pm',params={'query':'DOI:'+d,'format':'json'})
 if b:
  for a in json.loads(b)['resultList']['result']:
   if a.get('pmcid'):save('main','https://europepmc.org/articles/'+a['pmcid']+'?pdf=render')
if __name__=='__main__':
 print(set(titles)-D.keys(),flush=True)
 run(work,sorted(titles,key=lambda i:i in D),5)

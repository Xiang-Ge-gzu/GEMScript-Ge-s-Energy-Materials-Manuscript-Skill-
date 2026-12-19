from collect import *
def retry(i):
 d=D[i];p=P/i;x=d.split('/')[1]
 def grab(u,k):
  if list(p.glob(k+'.pdf')) or (p/(k+'.docx')).exists():return
  try:
   r=requests.get(u,timeout=16)
   b=r.content;print(i,r.status_code,len(b),b[:18],flush=True)
   if b.startswith((b'%PDF',b'PK')):
    (p/(k+('.pdf' if b.startswith(b'%PDF') else '.docx'))).write_bytes(b);(p/(k+'.url')).write_text(u)
  except:pass
 if i=='G17':grab('https://pmc-oa-opendata.s3.amazonaws.com/PMC11304273.1/ADVS-11-2401635-s004.docx','SI')
 if '1016/' in d:
  for pii in meta(i).get('alternative-id',[])[:1]:
   for ext in ['pdf','docx','doc']:grab('https://ars.els-cdn.com/content/image/1-s2.0-'+pii+'-mmc1.'+ext,'SI')
 if '1039/' in d:
  grab(f'https://www.rsc.org/suppdata/{x[:2]}/{x[2:4]}/{x}/{x}1.pdf','SI')
  grab(f'https://pubs.rsc.org/en/content/articlepdf/20{meta(i)["published"]["date-parts"][0][0]%100:02d}/{x[2:4]}/{x}','main')
 if '1002/' in d:
  grab('https://chemistry-europe.onlinelibrary.wiley.com/doi/pdf/'+d if i=='N02' else 'https://onlinelibrary.wiley.com/doi/pdf/'+d,'main')
  grab('https://onlinelibrary.wiley.com/doi/suppl/'+d+'/supinfo/'+x.replace('.','')+'-sup-0001.pdf','SI')
 if i=='G08':grab(json.loads((C/'G08open').read_bytes())['open_access']['oa_url'],'main')
run(retry,sorted(titles,key=lambda i:i!='G17'),5)

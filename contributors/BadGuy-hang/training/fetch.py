import requests,re,html,json,sys,concurrent.futures as cf
from pathlib import Path
sys.path.insert(0,'.libs')

P=Path('已分析文档库')
C=Path('cache');C.mkdir(exist_ok=True)
def get(url,f,**kw):
 f=C/f
 if f.exists():return f.read_bytes()
 try:
  r=requests.get(url,timeout=22,headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'},**kw)
  if r.ok:f.write_bytes(r.content);return r.content
  print(f,r.status_code,flush=True)
 except Exception as e: print(f,type(e).__name__,flush=True)
 return b''
s=' '.join(html.unescape(re.sub('<[^>]*>',' ',open('publications.html',encoding='utf8').read())).split())
a=re.split(r'\[\d+\]',s)[1:37]
keys='Well-aligned|Hydrophobic|A conjugatedly|Realizing Reusability|Printed interdigital|Quantitive|Realizing continuous|Alleviating|Elastic Polyurethane|Realizing Lean|Achieving|Realizing the reusability|Screening|Regulating|Deterministic|Conjugated super|Micro-tabless|Mechano|A conjugately|Deep Eutectic|Conjugately configured|A Conjugately|Closed-loop|Ternary|Synchronized|Strain|Pseudocapacitive|Deep Eutectic|Periodic|Cation-anion|Spinel|Endowing|Anomalous|Ionothermal|Correlation|A versatile'.split('|')
titles={('G%02d'%(25-i) if i<25 else 'B%02d'%(36-i)):x[x.index(k):].split('. ')[0].strip() for i,(x,k) in enumerate(zip(a,keys))}
def cr(i):
 b=get('https://api.crossref.org/works',i+'.json',params={'query.title':titles[i],'rows':1})
 if b:
  d=json.loads(b)['message']['items'][0];print(i,d['DOI'],d['title'][0][:44],flush=True)
def run(fn,items,n=5):
 with cf.ThreadPoolExecutor(n) as ex:list(ex.map(fn,items))
if __name__=='__main__':
 run(lambda x:get(*x),[('https://api.openalex.org/works?filter=author.orcid:0000-0001-7932-5606&per_page=100','oa'),('https://pub.orcid.org/v3.0/0000-0001-7932-5606/works','orcid')])
 run(cr,titles)

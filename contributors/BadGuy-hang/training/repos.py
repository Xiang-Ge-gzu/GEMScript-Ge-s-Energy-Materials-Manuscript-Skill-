from collect import *
def look(i):
 for name,url,params in [('figshare','https://api.figshare.com/v2/articles',{'resource_doi':D[i]}),('datacite','https://api.datacite.org/dois',{'query':'relatedIdentifiers.relatedIdentifier:"'+D[i]+'"'})]:
  try:
   r=requests.get(url,params=params,timeout=12)
   if r.ok:
    a=r.json();a=a if name=='figshare' else a['data']
    if a:print(i,name,[v.get('title',v['id']) for v in a],flush=True)
    (C/(i+name+'.json')).write_bytes(r.content)
   else:print(i,r.status_code,flush=True)
  except:print(i,'timeout',flush=True)
run(look,[i for i in D if not list((P/i).glob('*_SI.md'))],3)

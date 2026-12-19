from redlines import *
from urllib.parse import unquote
a=json.loads(Path('cache/revs.json').read_text('utf8'))
docs,ar=collect()
assert [(n,k) for n,f,k in docs]==[tuple(x[:2]) for x in a]
for i,(name,k,size,r,c) in enumerate(a):
 s=(out/f'R{i+1:03}.md').read_text('utf8')
 p,b,d=json.loads(Path('cache',k+'.rev').read_text('utf8'))
 assert len(d)==c and len(b)==r
 assert all(n and n<=len(p) for n,*_ in d)
 assert s.count('**批注**')==c
 assert sum(s.count(' · '+part+' #'+cid+'　')>0 for n,t,who,date,cid,v,part in b)==r
for f in out.glob('*.md'):
 s=f.read_text('utf8')
 for path in re.findall(r'\]\(((?:R\d|DR\d|\.\./revision%20process/)[^)\n]+)\)',s):
  assert (out/unquote(path)).is_file(),(f,path)
print('OK',len(docs),len(list(out.glob('*.md'))))

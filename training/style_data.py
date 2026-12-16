from pathlib import Path
import re,json,collections,difflib,sys
p=Path('批改记录')
a=json.loads(Path('cache/revs.json').read_text('utf8'))
pairs=[]
for i,n in re.findall(r'^## \[R(\d+)\].*? · P(\d+) · 单人修改', (p/'署名修订.md').read_text('utf8'),re.M):
 f,k,*_=a[int(i)-1]
 part,b,c,_=json.loads(Path('cache',k+'.rev').read_text('utf8'))[0][int(n)-1]
 pairs.append((i,n,b,c))
assert len(pairs)==189
def w(t):return re.findall(r"[a-zA-Z]+(?:[-'‐][a-zA-Z]+)*|\d+(?:\.\d+)?",t)
if __name__=='__main__':
 for j,(i,n,b,c) in enumerate(pairs,1):
  if not int(sys.argv[1])<=j<=int(sys.argv[2]):continue
  x,y=w(b),w(c)
  op=difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes()
  s=';'.join(' '.join(x[l:r])[:35]+'>'+ ' '.join(y[u:v])[:55] for t,l,r,u,v in op if t!='equal')
  print(j,i,n,len(x),len(y),s[:150] or c[:22])

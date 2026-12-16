from pathlib import Path
import re,sys,json,collections,unicodedata
P=Path('已分析文档库')
def normalize(s):
 s=unicodedata.normalize('NFC',s).translate(str.maketrans({'ﬁ':'fi','ﬂ':'fl','ﬀ':'ff','ﬃ':'ffi','ﬄ':'ffl','\xad':'','‐':'-','‑':'-'}))
 s=re.sub(r'</?(?:sub|sup)>','',s)
 s=re.sub(r'\[([^]\n]+)\]\(https?://[^)\n]*\)',r'\1',s)
 return ' '.join(s.replace('*','').replace('_','').lstrip('> #').split())
def read(f):
 return [normalize(z) for z in re.split(r'\n\s*\n',f.read_text('utf8'))]
papers={f.parent.name:read(f) for f in sorted(P.glob('*/main.md'))}
if __name__=='__main__':
 for i,A in papers.items():
  if len(sys.argv)>1 and i not in sys.argv:continue
  print(i,len(A),' '.join(str(j)+s[:13] for j,s in enumerate(A) if re.search(r'^(?:[■▪\d. ]*)(abstract|introduction|results|discussion|conclu|experimental|materials and|methods|acknow|conflicts?|supporting|references|data avail|CRediT|declaration|in summary|notes and|summary|author info|author cont|associated|keywords)',s,re.I) or s.startswith('A B S T')))

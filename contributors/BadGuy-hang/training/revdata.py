from pathlib import Path
import re,zipfile,hashlib,subprocess,collections,xml.etree.ElementTree as E,difflib,html
src=Path('revision process');out=Path('批改记录');out.mkdir(exist_ok=True)
def hashb(b):return hashlib.sha256(b).hexdigest().upper()
def collect():
 seen={};docs=[];archive=[]
 for f in sorted(src.rglob('*')):
  if not f.is_file() or f.suffix.lower() not in ('.doc','.docx') or f.name.startswith('~$'):continue
  key=hashb(f.read_bytes());name=f.relative_to(src).as_posix()
  file=f if f.suffix.lower()=='.docx' else Path('cache/legacy',key+'.docx')
  docs.append((name,file,key));seen.setdefault(key,name)
 for f in sorted(src.rglob('*')):
  if f.suffix not in ('.zip','.rar'):continue
  if f.suffix=='.zip':
   z=zipfile.ZipFile(f);items=[(n,z.read(n)) for n in z.namelist() if n.lower().endswith(('.docx','.doc'))]
  else:
   r=subprocess.run(['tar','-tf',f],capture_output=True)
   if r.returncode:archive.append(f'- {f.name} 无法读取，大小 {f.stat().st_size} 字节');continue
   items=[(n,subprocess.check_output(['tar','-xOf',f,n])) for n in r.stdout.decode('utf8','replace').splitlines() if n.endswith('.docx')]
  for n,b in items:
   key=hashb(b);name=f.relative_to(src).as_posix()+' / '+n.split('/')[-1]
   archive.append('- '+name+' → '+seen.get(key,'独立稿'))
   if key not in seen:
    file=Path('cache',key+'.docx');file.write_bytes(b);docs.append((name,file,key));seen[key]=name
 return docs,archive
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
def tag(x):return x.tag.split('}')[-1]
def attr(x,k):return x.get(W+k,'')
if __name__=='__main__':
 docs,ar=collect();print(len(docs),*ar,sep='\n')
 counts=collections.Counter()
 for name,f,k in docs:
  try:
   z=zipfile.ZipFile(f)
   for n in z.namelist():
    if re.match('word/(document|footnotes|endnotes|header[0-9]+|footer[0-9]+|comments|styles|numbering).xml$',n):
     root=E.fromstring(z.read(n))
     counts.update((tag(x),attr(x,'author')) for x in root.iter() if W+'author' in x.attrib)
  except Exception as e:print(name,e)
 print(counts.most_common(45))

from collect import *
import zipfile
def verify():
 total=0;low=[];sizes=[];pages=0
 for i in titles:
  f=P/i/'main.md'
  if not f.exists():continue
  total+=1
  t=f.read_text('utf8')
  assert re.search(r'\]\('+i+r'/main.md\)',(P/'目录.md').read_text('utf8'))
  if (P/i/'inbox.docx').exists():
   assert len(t)>1000;continue
  chunks=re.split('<!-- Page [0-9]+ -->',t)[1:];pages+=len(chunks)
  assert len(chunks)==len(json.loads((C/(i+'.layout.json')).read_bytes())),i
  body=re.split(r'(?im)^[\s#*_\d.■]*?(?:references|bibliography|literature cited)[\s*_]*?$', '\n'.join(chunks[1:]))[0]
  prose=[s for s in re.split(r'\n\s*\n',body) if len(re.findall('[a-z]{3,}',s))>=35 and not re.match(r'^[#*_ ]*(?:fig\.|figure|table|\[\d+\])',s,re.I)]
  sizes.append((len(prose),i))
  if len(prose)<6:low.append(i)
  assert '](main.md)' in (P/i/'meta.md').read_text('utf8')
 print('Papers',total,'pages',pages,'few paragraphs',low,'min',sorted(sizes)[:5])
 assert total+len((P/'缺正文DOI.txt').read_text('utf8').splitlines())==len(D)
if __name__=='__main__':verify()

from inspect_inbox import *
for f in Path('未参与训练').glob('*.pdf'):
 with pdf.open(f) as doc:
  print(f.name[:12],doc.embfile_names(),[(p.number+1,flat[:55]) for p in doc if (flat:=' '.join(p.get_text().split())) and (re.search('supplementary (information|material)|supporting information|electronic supplementary|supplemental information',flat[:250],re.I) or p.number==len(doc)-1 or (p.number==0 and f.name.startswith(('A versatile','Alleviating'))))],list(set(l.get('uri','') for p in doc for l in p.get_links() if 'suppdata' in l.get('uri',''))))

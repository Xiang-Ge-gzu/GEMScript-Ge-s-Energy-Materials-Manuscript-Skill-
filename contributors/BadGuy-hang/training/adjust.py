from pathlib import Path
p=Path('corpus.py')
s=p.read_text('utf8').replace("  if k=='X':continue",r"""  if i=='B09' and n==22:k='A'
  if k=='X':continue
  if i=='B03' and n==68:s=s.replace('|---|','').replace('|',' ')
  if i=='G25' and n==35:s='shape fidelity upon deposition. This behavior is characteristic of inks suitable for high-loading direct ink writing, as conclusively demonstrated by the successful printing of high-resolution, crack-free interdigitated patterns (Figs. 2 & 3).'
  if i=='G25' and n==42:s+='F200) to systematically analyze phase composition, surface morphology, and nanocomposite microstructure, respectively. The hydrophilicity of the porous cellulose fabric substrate was tested using a contact angle/surface tension goniometer (CA, Dataphysics OCA 20).'""").replace("   if s.startswith('|')",r"""   s=s.replace('||','∥').split(' KEYWORDS:')[0]
   s=re.sub(r'(?:Received|Accepted) \d+\w* \w+ \d{4},? |DOI: 10\.1039/\w+ |www.rsc.org/MaterialsA ','',s).replace('selfrsc.li/energy-advances discharge','self-discharge')
   if s.startswith('|')""").replace("r'@|https?",r"r'@[\w-]+\.\w|https?").replace("s=s.replace(w,'',1)","s=s.replace(w,'',1)").replace("if i=='G11' and n==8", "if i=='G11' and n==8").replace(" s=re.sub(r'(?i)</?",r""" s=re.split(r'(?i)(?:reproduced|adapted) (?:with|from|by)|copyright \d{4}',s)[0]
 s=re.sub(r'(?i)</?""")
s=s.replace("if len(re.findall('[a-zA-Z]{2,}',s))<3","if len(re.findall('[a-zA-Z]{2,}',s))<3 and not re.match('^[a-z].*[.]$',s)")
p.write_text(s,'utf8')

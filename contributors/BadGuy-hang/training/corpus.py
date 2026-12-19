from segments import *
import hashlib
base=Path('写作语料');base.mkdir(exist_ok=True)
names=dict(A='Abstract',I='Introduction',M='Methods',R='Results and Discussion',C='Conclusion',F='Figure captions',V='Review body')
mapping={s.split()[0]:{int(x[1:]):x[0] for x in s.split()[1:]} for s in Path('chapter_map.txt').read_text('utf8').splitlines() if s}
order={'G17':([7,8,9,10,11,12,13],[8,11,7,9,13]),'G22':([7,8,9,10,11],[8,10,7,11]),'G05':(list(range(22,34)),[29,30,31,32,22,23,24,25,26,33]),'G10':(list(range(65,76)),[71,72,73,65,66,67,68,70,74,75]),'G25':(list(range(36,44)),[36,38,39,40,41,42,37,43])}
def chunks(i,A):
 d=mapping[i];section='X';parts={}
 for n,s in enumerate(A):
  section=d.get(n,section);parts[n]=section
 seq=list(range(len(A)))
 if i in order:
  a,b=order[i];seq[a[0]:a[-1]+1]=b
 for n in seq:
  k=parts[n];s=A[n]
  if i=='B09' and n==22:k='A'
  if k=='X':continue
  if i=='B03' and n in (68,209):s=s.replace('|---|','').replace('|',' ')
  if i=='G25' and n==35:s='shape fidelity upon deposition. This behavior is characteristic of inks suitable for high-loading direct ink writing, as conclusively demonstrated by the successful printing of high-resolution, crack-free interdigitated patterns (Figs. 2 & 3).'
  if i=='G25' and n==42:s+='F200) to systematically analyze phase composition, surface morphology, and nanocomposite microstructure, respectively. The hydrophilicity of the porous cellulose fabric substrate was tested using a contact angle/surface tension goniometer (CA, Dataphysics OCA 20).'
  if i in ('B05','B06'):s=s.replace('�C','°C')
  if i=='B06' and n==54:s=s.replace('|---|',' ').replace('|','')
  if i=='B05' and n==11:
   s=s.split(' � 2014')[0]
   for w in ['Article history: ','Received 19 August 2014 ','Accepted 11 September 2014 ','Available online 2 October 2014 ','Keywords: ','Manganese oxide ','Manganese carbonate ','Ionic liquid Adsorption ','Mesocrystal ']:s=s.replace(w,'',1)
  if k=='A':
   s=s.replace('||','∥').split(' KEYWORDS:')[0]
   s=re.sub(r'(?:Received|Accepted) \d+\w* \w+ \d{4},? |DOI: 10\.1039/\w+ |www.rsc.org/MaterialsA ','',s).replace('selfrsc.li/energy-advances discharge','self-discharge')
   if s.startswith('|'):s=s.strip('|').split('|')[-1].split('�2022')[0]
   if i=='G01':
    for w in ['Keywords: ','Pseudo-capacitor ','Volumetric capacity ','Niobium oxide ','Oxygen deficiency In-situ characterization ']:s=s.replace(w,'',1)
   if i=='G23':s=s.split('Keywords: ')[-1].replace('selfSelf-discharge discharge','self-discharge').replace('electroSupercapacitor lytes','electrolytes').replace('Conjugated configuration Pre-sodiation ','').replace('and Na0.44MnO2 sodium-empty','and sodium-empty')
   if i=='G20':
    s=s.split('Keywords: ')[-1].replace('Supercapacitors strategies','strategies').replace('is Self-discharge far','is far').replace('Pseudocapacitive materials Conjugatedly configured supercapacitor ','')
   if i=='G18':s=s.split(' Abstract ')[1].split(' Keywords:')[0]
   s=re.sub('^abstract[: ]+','',s,flags=re.I)
  if i=='N03' and n==12:s=re.sub(r'Typical examples include.*?\[xxx\] ','',s)
  if i=='N03' and n==14:s=re.sub(r'By charging the .*?aging for xxx,.*?0\.04 V\. ','',s)
  if i=='G11' and n==8:s='S'+s
  if i=='G18':
   for j,sep,u,v in [(9,'2. Experimental section','I','M'),(18,'3. Results and discussions','M','R'),(21,'Fig. 1.','R','F'),(24,'3.2. General feasibility','F','R'),(27,'Fig. 2.','R','F'),(39,'4. Conclusion','F','C')]:
    if j==n:
     l,r=s.split(sep,1);yield u,l,n
     s=(sep if j in (21,24,27) else '')+r;k=v
     if j==27:s=s.split('3.3. Evaluation')[0]
     break
  if re.match(r'^(?:Fig\s*\.|Figure)\s*\d+(?:[.: |]|$)',s,re.I) and not re.match(r'^(Fig\.|Figure)\s*\d+ (shows?|illustrates?|presents?|displays?|depicts?|demonstrates?|gives?|compares?|indicates?|summarizes?)\b',s,re.I):k='F'
  yield k,s,n
def clean(s):
 s=s.translate(str.maketrans({'\ue103':'fi','\ue104':'fl','\ue09d':'ft','\ue0c8':'⟦缺字⟧','\uf06e':'⟦缺字⟧'}))
 if 'contributed equally to this work' in s:return ''
 s=re.split(r'(?i)(?:reproduced|adapted) (?:with|from|by)|copyright \d{4}',s)[0]
 s=re.sub(r'(?i)</?(?:mark|u|b|i|span|em)>','',s)
 s=re.sub(r'-<br>(?=[a-z])','',s).replace('<br>',' ')
 if re.search(r'©|^pubs[.]acs|^dx.doi|^The Journal of Physical|^Available online|^Y. Xiong et al. Chemical Engineering|@[\w-]+\.\w|https?://|www\.|copyright|all rights reserved|University,|ORCID identification|This preprint research|View Article Online|[Pp]age \d+ of \d+|^(?:Received[: ]|Corresponding author|This journal|[†✩©ª]|10\.\d{4}/|Table\s*\d|Electronic supplementary|Additional supporting|This is an open access|This article is protected|This article has been|Downloaded |Adv\. (?:Sci|Sustainable)|Journal of |Chemical Engineering Journal|Energy Storage Materials|Mining, Metallurgy|ChemSusChem|ACS (?:Omega|Energy|Applied)|Carbon Neutralization|ChemElectroChem|Angew\. Chem|Green Chem\.|Energy Adv\.|J\. Mater\. Chem\.|Chem\. Commun\.|Vol\.:|[|]|<|!\[)|et al\..{0,45}$',s,re.I):return ''
 if re.match(r'^[\d.■ |]*(?:abstract|introduction|results(?: and discussions?)?|discussion|conclusions?|experimental(?: section| details| section/methods)?|materials and methods|methodology|methodologies|summary and outlook|material and methods)\s*$',s,re.I):return ''
 if re.match(r'^\d+(?:\.\d+)+\.? ',s) and len(s)<140:return ''
 if len(re.findall('[a-zA-Z]{2,}',s))<3 and not re.match('^[a-z].*[.]$',s):return ''
 s=re.sub(r'\[(?:[\d,–−\- ;a-z]+)\]','',s)
 s=re.sub(r'\s+([,.;:])',r'\1',s)
 s=re.sub(r'(?<=\d)\s*�\s*C\b',' °C',s)
 s=re.sub(r'\b(g|cm|s|min|mg|mV|A|K|m|h)�(?=[123]\b)',r'\1−',s)
 return s.replace('�','⟦缺字⟧').strip()
def build(i):
 A=papers[i];result=collections.defaultdict(list)
 for k,s,n in chunks(i,A):
  s=clean(s)
  if not s:continue
  L=result[k]
  if L and (not re.search(r'[.?!:;][\d\])]*$',L[-1]) and not re.match(r'^(?:Fig\.|Figure) ',s,re.I)):
   sep='' if L[-1].endswith('-') else ' '
   if L[-1].endswith('-') and re.match(r'^(?:egy|tion|ment|ing|ity|ture|cal|ly|ance|ations|sion|ed|ence|tional|tive|terial|trode|trodes|mance|perature|tronic|lurgical|er|able|sity|ment|tions|sive|ization|tivity|trolyte|tance|bility)\b',s):L[-1]=L[-1][:-1]
   L[-1]+=sep+s
  else:L.append(s)
 return {k:'\n\n'.join(x) for k,x in result.items()}
def tok(s):return re.findall(r"[a-z]+(?:-[a-z]+)*",s.lower())
data={i:build(i) for i in papers if i in mapping}
if __name__=='__main__':
 for i,d in data.items():
  print(i,*[len(tok(d.get(k,''))) for k in names],d.get('C','')[:26])

from collect import *
import pymupdf as pdf,zipfile,xml.etree.ElementTree as ET
def inbox():
 for f in Path('未参与训练').rglob('*.pdf'):
  if re.search(r'(?i)(?:^|[ _.-])si(?:[ _.-]|$)|supporting|supplement|mmc\d|cover[ _-]*letter',f.name):continue
  try:
   with pdf.open(f) as doc:
    s=doc[0].get_text()+' '+str(doc[0].get_links())+' '+str(doc.metadata)
    if re.search(r'(?i)supporting information|supplementary (?:materials?|information)|supplemental information',s[:180]):continue
    match=[i for i,d in D.items() if d.lower() in re.sub(r'\s+','',s.lower())]
    print(match,len(doc),f.name[:26])
    if len(match)==1:yield match[0],f
  except Exception as e:print(e)
local={}
for f in Path('revision process').rglob('*.docx'):
 for k,v in {'9.20 submitted':'G18','angew SI-':'G24','Revised SI.docx':'G08','Supporting_information.docx':'B08'}.items():
  if k in str(f) and ('SI' in f.name or 'Supporting' in f.name):local[v]=f
if __name__=='__main__':
 list(inbox())
 for i,f in local.items():
  root=ET.fromstring(zipfile.ZipFile(f).read('word/document.xml'))
  print(i,''.join(t.text or '' for t in root.iterfind('.//{*}t'))[:190])

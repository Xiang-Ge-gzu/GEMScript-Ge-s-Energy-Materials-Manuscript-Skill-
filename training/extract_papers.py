from inspect_inbox import *
import hashlib
import pymupdf4llm as m,shutil,traceback
for i,f in inbox():
 dest=P/i/'inbox.pdf'
 if not dest.exists():shutil.copyfile(f,dest)
for i in titles:
 f=P/i/'inbox.pdf'
 if not f.exists():f=P/i/'main.pdf'
 if not f.exists():continue
 target=C/(i+'.layout.json')
 stamp=target.with_suffix('.sha256')
 digest=hashlib.sha256(f.read_bytes()).hexdigest()
 if target.exists() and stamp.exists() and stamp.read_text()==digest:continue
 try:
  pages=m.to_markdown(str(f),page_chunks=True,show_progress=False,use_ocr=False)
  target.write_text(json.dumps([p['text'] for p in pages],ensure_ascii=False),'utf8')
  stamp.write_text(digest)
  print(i,len(pages),sum(len(p['text']) for p in pages),flush=True)
 except Exception:raise

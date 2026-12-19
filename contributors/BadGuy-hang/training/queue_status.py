"""Local input queue. No network, model calls or file moves."""
from pathlib import Path
import time,sys,os,hashlib,json,re
from datetime import datetime
here=Path(__file__).resolve().parent
box=here/'未参与训练';store=here/'写作语料';catalog=store/'已纳入.json';raw=here/'已分析文档库'
pidfile=store/'监听.pid'
def scan():
 files=sorted(f for f in box.rglob('*') if f.is_file() and not f.name.startswith(('~$','.')) and f.suffix.lower() in ('.pdf','.docx','.doc','.zip','.rar','.txt','.md') and f.name!='清单.md')
 return files,[(str(p),p.stat().st_size,p.stat().st_mtime_ns) for p in files+[catalog]]
def digest(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def update():
 known=json.loads(catalog.read_text('utf8'));seen={r['hash']:i for i,r in known.items()}
 for a in raw.glob('*/*_SI.*'):
  if a.suffix.lower() in ('.docx','.pdf'):seen[digest(a)]=a.parent.name+' SI'
 for a in (store/'投稿信/新增原件').glob('*.docx'):seen[digest(a)]=a.stem
 lines=['# 未参与训练','','正文、SI、投稿信和修改稿统一放在这里，原名即可。清单只核对文件，不会调用模型。发送“更新语料”后再分析、核验并更新技能。','','[已分析文档库](../已分析文档库/目录.md) · [风格分析](../写作语料/写作风格分析.md)','','## 新增文件','']
 fs,_=scan()
 if not fs:lines.append('暂无待处理文件。')
 for f in fs:
  key=digest(f)
  status='与 '+seen[key]+' 完全相同，跳过' if key in seen else '待匹配与核验'
  lines.append(f'- {f.relative_to(box)} · {status}');seen.setdefault(key,str(f.relative_to(box)))
 lines.extend(['','## 已知题录中尚无可用正文的论文',''])
 for f in sorted(raw.glob('*/meta.md')):
  i=f.parent.name
  if i not in known:
   text=f.read_text('utf8');m=re.search(r'https://doi.org/[^)\s]+',text)
   lines.append(f"- {i} · [{text.splitlines()[0][2:]}]({m[0]})" if m else '- '+i)
 lines+=['',f'已纳入 {len(known)} 篇。上次核对于 '+datetime.now().strftime('%Y-%m-%d %H:%M:%S')+'。']
 tmp=box/('.queue-'+str(os.getpid())+'.tmp')
 tmp.write_text('\n'.join(lines)+'\n','utf8');tmp.replace(box/'清单.md')
 return len(fs)
if __name__=='__main__':
 if '--watch' not in sys.argv:print(update())
 else:
  pid=str(os.getpid());pidfile.write_text(pid);previous=None
  while pidfile.exists() and pidfile.read_text()==pid and box.exists():
   try:
    _,sig=scan()
    if sig!=previous:
     time.sleep(1)
     if scan()[1]==sig:update();previous=sig
   except (OSError,ValueError):pass
   time.sleep(4)

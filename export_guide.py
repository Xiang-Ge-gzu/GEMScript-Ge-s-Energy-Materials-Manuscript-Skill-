from pathlib import Path
import re
root=Path(__file__).resolve().parent
skill=root/'ge-lab-writing'
parts=['# ge老师蒸馏计划 · 跨平台写作指南','下文已内嵌全部写作规则。引用的文件名对应本指南中的同名章节，无需读取本机文件。']
for p in [skill/'SKILL.md',*sorted((skill/'references').glob('*.md'))]:
 s=re.sub(r'\[([^\]]+)\]\((?:references/)?([\w-]+\.md)\)',r'\1（见 \2）',p.read_text('utf-8-sig'))
 parts.extend(['# '+p.name,s.strip()])
(root/'跨平台写作指南.md').write_text('\n\n'.join(parts)+'\n','utf8')

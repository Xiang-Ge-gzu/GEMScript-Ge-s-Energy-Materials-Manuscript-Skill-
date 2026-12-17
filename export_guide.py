from pathlib import Path
import re
root=Path(__file__).resolve().parent
skill=root/'ge-lab-writing'
parts=['# ge老师蒸馏计划 · 跨平台写作指南','本指南包含所有模块。请按 SKILL.md 的入口选择对应小节，未选小节不执行。参考案例只供措辞对照，不得改动已冻结的科学内容。单文件整体载入时不节省输入长度。需要真正按文件加载时请安装技能包。']
for p in [skill/'SKILL.md',*sorted((skill/'references').glob('*.md'))]:
 s=re.sub(r'\[([^\]]+)\]\((?:references/)?([\w-]+\.md)\)',r'\1（见 \2）',p.read_text('utf-8-sig'))
 parts.extend(['# '+p.name,s.strip()])
(root/'跨平台写作指南.md').write_text('\n\n'.join(parts)+'\n','utf8')

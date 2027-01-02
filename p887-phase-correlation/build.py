from pathlib import Path
p=Path(__file__).parent
s=(p/'shell.html').read_text().replace('__CORE__',(p/'core.js').read_text()).replace('__UI__',(p/'ui.js').read_text())
if (p/'levels.json').exists(): s=s.replace('__LEVELS__',(p/'levels.json').read_text())
(p/'index.html').write_text(s)

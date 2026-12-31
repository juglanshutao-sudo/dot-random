from pathlib import Path as P
s=P('shell.html').read_text().replace('/*CORE*/',P('core.js').read_text()).replace('/*UI*/',P('ui.js').read_text())
if P('levels.json').exists():s=s.replace('/*LEVELS*/',P('levels.json').read_text())
P('index.html').write_text(s)

import json
from pathlib import Path
r=json.loads(Path('evidence/raw.json').read_text())
s=[]
for k,name in [('dead','死端'),('diameter','直径'),('branch3','三路口'),('branch4','四路口')]:
 v=[a['stats'][k]-b['stats'][k] for a,b in zip(r[::2],r[1::2])]
 s.append([name,sum(i>0 for i in v),v.count(0),sum(i<0 for i in v)])
ui=Path('ui.js').read_text().replace('/*CSV*/',json.dumps(Path('evidence/metrics.csv').read_text())).replace('/*SUMMARY*/',json.dumps(s,ensure_ascii=False))
Path('index.html').write_text(Path('shell.html').read_text().replace('/*CORE*/',Path('core.js').read_text()).replace('/*UI*/',ui))

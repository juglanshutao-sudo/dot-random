import json
from pathlib import Path
p=Path;r=json.loads(p('evidence/raw.json').read_text());s=[]
for i,n in enumerate([16,32,64,128]):
 e=[abs(x['rows'][i]['error']) for x in r];s.append([n,sum(e)/len(e),max(e)])
ui=p('ui.js').read_text().replace('/*CSV*/',json.dumps(p('evidence/metrics.csv').read_text())).replace('/*STATS*/',json.dumps(s))
p('index.html').write_text(p('shell.html').read_text().replace('/*CORE*/',p('core.js').read_text()).replace('/*UI*/',ui))

import json
from pathlib import Path
p=Path;r=json.loads(p('evidence/raw.json').read_text());s=[[i,sum(x['rows'][i]['err'] for x in r)/len(r),sum(x['rows'][i]['gap'] for x in r)/len(r)]for i in [0,2,4,6]]
ui=p('ui.js').read_text().replace('/*CSV*/',json.dumps(p('evidence/metrics.csv').read_text())).replace('/*STATS*/',json.dumps(s))
p('index.html').write_text(p('shell.html').read_text().replace('/*CORE*/',p('core.js').read_text()).replace('/*UI*/',ui))

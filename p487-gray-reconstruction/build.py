import json
from pathlib import Path
p=Path;r=json.loads(p('evidence/raw.json').read_text());d=[x['cubic']['mae']-x['linear']['mae'] for x in r];s=[sum(x<-1e-12 for x in d),sum(abs(x)<=1e-12 for x in d),sum(x>1e-12 for x in d),sum(x['cubic']['over']>0 for x in r),sum(x['cubic']['localOver']>0 for x in r)]
ui=p('ui.js').read_text().replace('/*CSV*/',json.dumps(p('evidence/metrics.csv').read_text())).replace('/*SUMMARY*/',json.dumps(s))
p('index.html').write_text(p('shell.html').read_text().replace('/*CORE*/',p('core.js').read_text()).replace('/*UI*/',ui))

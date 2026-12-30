import gzip,json
from pathlib import Path
p=Path;r=json.loads(gzip.decompress(p('evidence/raw.json.gz').read_bytes()));s=[dict(r=x['r'],x0=x['x0'],tail=x['x'][-32:])for x in r]
u=p('ui.js').read_text().replace('/*CSV*/',json.dumps(p('evidence/metrics.csv').read_text())).replace('/*SWEEP*/',json.dumps(s))
p('index.html').write_text(p('shell.html').read_text().replace('/*CORE*/',p('core.js').read_text()).replace('/*UI*/',u))

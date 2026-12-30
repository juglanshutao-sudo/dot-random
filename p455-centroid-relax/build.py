from pathlib import Path
import json
p=Path;r=json.loads(p('evidence/raw.json').read_text());ss=[]
for k,name in [('mse','MSE'),('cv','面积 CV')]:
 d=[x['steps'][-1][k]-x['steps'][0][k] for x in r];ss.append([name,sum(x< -1e-12 for x in d),sum(abs(x)<=1e-12 for x in d),sum(x>1e-12 for x in d)])
ui=p('ui.js').read_text().replace('/*CSV*/',json.dumps(p('evidence/metrics.csv').read_text())).replace('/*SUMMARY*/',json.dumps(ss,ensure_ascii=False))
p('index.html').write_text(p('shell.html').read_text().replace('/*CORE*/',p('core.js').read_text()).replace('/*UI*/',ui))

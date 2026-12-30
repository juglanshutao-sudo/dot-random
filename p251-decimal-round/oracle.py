from pathlib import Path
from decimal import Decimal,getcontext,ROUND_HALF_UP,ROUND_HALF_EVEN,ROUND_FLOOR,ROUND_CEILING
import json
getcontext().prec=100
rows=json.loads((Path(__file__).parent/'evidence/experiment.json').read_text());assert len(rows)==1200
for r in rows:
 x=Decimal(r['source'])*10**r['p'];m=r['mode']
 expect=(x+Decimal('.5')).to_integral_value(rounding=ROUND_FLOOR) if m=='positive' else x.to_integral_value(rounding={'away':ROUND_HALF_UP,'even':ROUND_HALF_EVEN,'floor':ROUND_FLOOR,'ceil':ROUND_CEILING}[m])
 assert int(expect)==int(r['exactUnits']);assert Decimal(r['exact'])*10**r['p']==expect
 assert Decimal(r['approx'])*10**r['p']==int(r['approxUnits']);assert int(r['differenceUnits'])==int(r['approxUnits'])-int(expect);assert r['different']==(expect!=int(r['approxUnits']))
print('PASS all 1200 Python Decimal independent exact rounding, displayed units and differences')

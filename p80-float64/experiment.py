import random,struct,json,math
from fractions import Fraction
r=random.Random(80)
rows=[]
for i in range(200):
 s=('-' if r.randrange(2) else '')+str(r.randrange(1,10**20))+'e'+str(r.randrange(-350,300))
 val=float(s); h=struct.pack('>d',val).hex()
 error=str(Fraction(val)-Fraction(s)) if math.isfinite(val) else None
 rows.append(dict(input=s,hex=h,error=error))
with open('evidence/reference.json','w') as f:json.dump(rows,f)

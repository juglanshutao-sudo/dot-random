# Algebraic check of each saved state in the known eigenbasis.
import json,math,gzip
rows=json.load(gzip.open('evidence/experiment.json.gz','rt')); count=0
for r in rows:
 for t in r['trace']:
  c=[sum(r['Q'][i][j]*t['x'][i] for i in range(3)) for j in range(3)]
  ray=sum(l*c0*c0 for l,c0 in zip(r['lambda'],c))
  res=math.hypot(*[(l-ray)*c0 for l,c0 in zip(r['lambda'],c)])
  assert abs(ray-t['rho'])<2e-14
  assert abs(res-t['residual'])<2e-14
  count+=1
print('known-spectrum states verified',count)

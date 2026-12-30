import json,math
r=json.load(open('evidence/profiles.json'))['cases'];n=0
for c in r:
 sx,sy,sw,d=c['input']
 for q in c['actual']:
  # independently recompute integrated alpha coverage (red channel 35 on white)
  thick=sum(255-x for x in q['profile'])/220
  occupied=[i for i,v in enumerate(q['axis']) if 5<=i<len(q['axis'])-5 and v<250]
  length=max(occupied)-min(occupied)+1
  expected_t=sw if q['id']=='constant' else sw*(sy if d=='h' else sx)*q['k']/100
  expected_l=(sx if d=='h' else sy)*q['k']
  assert abs(thick-expected_t)<=1.5 and abs(length-expected_l)<=2.5
  assert abs(thick-q['thickness'])<1e-7 and abs(length-q['length'])<1e-7
  n+=1
print('PASS',n,'archived actual stroke/axis pixel cross sections vs perpendicular geometry')

import json
r=json.load(open('evidence/events.json'))['cases']
for q in r:
 a=q['native'];f=a['flags'];assert len(f)==8 and all(isinstance(x,bool)for x in f)
 counts=[sum(f[:3]),sum(f[3:6]),sum(f[6:9])];assert a['counts']==counts and counts[1]<=1 and counts[2]<=1
 assert len(q['logs'])<=16
 if q['step'] in ['initial','reset']:assert not any(f)
print('PASS',len(r),'archived actual open flags/counts, independent named exclusivity and reset')

import json
def ref(raw):
 def num(k,f):
  try:return float(raw[k])
  except (ValueError,TypeError):return f
 lo=num('min',0);hi=max(lo,num('max',1))
 def c(x,a,b):return min(b,max(x,a))
 low=c(num('low',lo),lo,hi);high=c(num('high',hi),low,hi)
 return dict(min=lo,max=hi,value=c(num('value',0),lo,hi),low=low,high=high,optimum=c(num('optimum',(lo+hi)/2),lo,hi))
def check(r):
 assert ref(r['raw'])==r['native']==r['ref'] and r['labelCount']==1,r
if __name__=='__main__':
 a=json.load(open('evidence/states.json'));assert len(a['cases'])==960 and len(a['ax'])==8
 for c in a['cases']:check(c['actual'])
 for c in a['ax']:
  check(c['actual']);assert c['role']['value']=='meter' and c['name']['value']=='实验量表'
  n=c['actual']['native'];props={p['name']:p['value']['value'] for p in c['properties'] if p['name'] in ['valuemin','valuemax']}
  assert c['value']['value']==n['value'] and props=={'valuemin':n['min'],'valuemax':n['max']}
 print('PASS 960 archived native meter attribute normalization states, 8 accessibility role/name snapshots, independent defaults/clamps including degenerate range')

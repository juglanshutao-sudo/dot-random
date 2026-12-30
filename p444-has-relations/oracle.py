import pathlib,json
d=json.loads((pathlib.Path(__file__).parent/'evidence/matches.json').read_text())
assert len(d['cases'])==128
weights={'direct':[0,2,0],'desc':[0,2,0],'next':[0,3,0],'later':[0,3,0],'strong':[1,1,0],'where':[0,1,0],'invalid':None,'pseudo':None}
for case in d['cases']:
 a,b,c=case['flags'];k=case['mode'];rv=case['rival'];m={'direct':[a,False,c],'desc':[a,b,c],'next':[b,c,False],'later':[b or c,c,False],'strong':[a,b,c],'where':[a,b,c],'invalid':[None]*3,'pseudo':[None]*3}[k]
 assert case['actual']['weight']==weights[k]
 for i,r in enumerate(case['actual']['results']):
  assert r['match']==m[i]
  assert r['winner']==('target' if m[i] and (not rv or tuple(weights[k])>(0,2,0)) else 'rival' if rv else 'base')
print('128 saved states, 384 matching decisions and 384 cascade results independently recomputed PASS')

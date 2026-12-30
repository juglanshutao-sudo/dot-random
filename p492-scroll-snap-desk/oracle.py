import pathlib,json,collections
d=json.loads((pathlib.Path(__file__).parent/'evidence/scroll.json').read_text());assert len(d['cases'])==135 and len(d['wheel'])==6
stats=collections.defaultdict(list)
def check(z,mode,req=None):
 expected=[max(0,min(z['max'],12+144*i-z['pad'])) for i in range(6)]
 assert z['starts']==[12+144*i for i in range(6)] and expected==z['positions']
 delta=min(abs(z['scroll']-i) for i in expected);assert z['near']['distance']==delta and 0<=z['scroll']<=z['max']
 if mode=='mandatory':assert delta<=1
 elif mode=='none' and req is not None:assert abs(z['scroll']-max(0,min(z['max'],req)))<=1
 return delta<=1
for k in d['cases']:stats[k['mode']].append(check(k['actual'],k['mode'],k['request']))
for k in d['wheel']:assert k['after']['scroll']>k['before'];check(k['after'],k['mode'])
for k,v in stats.items():print(k,'at candidate / total',sum(v),len(v))
for x in d['wheel']:print('wheel',x['viewport'],x['mode'],x['before'],'->',x['after']['scroll'])
print('135 archived scroll requests and 6 physical wheel stable outcomes independently checked PASS')

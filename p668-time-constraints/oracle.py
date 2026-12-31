import pathlib,json,collections
z=json.loads((pathlib.Path(__file__).parent/'evidence/states.json').read_text());assert len(z['cases'])==192
def ms(s):
 try:
  q=s.split(':');h,m=map(int,q[:2]);assert len(q) in [2,3] and 0<=h<24 and 0<=m<60
  sec=0;frac=0
  if len(q)==3:
   t=q[2].split('.');sec=int(t[0]);assert 0<=sec<60
   if len(t)==2:frac=int(t[1].ljust(3,'0'))
  return (h*3600+m*60+sec)*1000+frac
 except:return None
pairs={};count=collections.Counter()
for c in z['cases']:
 a=c['actual'];cfg=c['config'];v=ms(a['s']);l=ms(cfg['min']);h=ms(cfg['max']);base=l if l is not None else ms(cfg['base']) or 0;rev=l is not None and h is not None and l>h
 miss=v is None and cfg['required'];u=v is not None and ((h<v<l) if rev else l is not None and v<l);o=v is not None and ((h<v<l) if rev else h is not None and v>h);step=v is not None and cfg['step']!='any' and (v-base)%(int(cfg['step'])*1000)!=0
 e=dict(num=v,valueMissing=miss,rangeUnderflow=u,rangeOverflow=o,stepMismatch=step,badInput=False,valid=not(miss or u or o or step));assert all(a[k]==x for k,x in e.items()) and ms(a['value'])==v
 count['reversed_gap_both']+=rev and u and o;count['valid']+=e['valid'];count['stepMismatch']+=step
 pairs.setdefault((a['i'],a['s']),[]).append(a)
assert len(pairs)==96 and all(len(v)==2 and v[0]==v[1] for v in pairs.values())
print(z['browser'],'192 native time states, 96 identical timezone pairs, flags',dict(count),'PASS')

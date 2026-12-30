import pathlib,json
z=json.loads((pathlib.Path(__file__).parent/'evidence/geometry.json').read_text());assert len(z['cases'])==72;normal=0;maxover=0
for c in z['cases']:
 r=c['actual'];f,h=r['f'],r['h'];a=max(f,h) if r['id']=='root' else h;x=0 if r['d']=='left' else r['parentWidth']-80
 assert r['parent']==r['nextY']==a and r['floatBottom']==f and r['overflow']==max(0,f-a) and r['floatX']==x
 if r['id']=='normal':normal+=r['overflow']>0;maxover=max(maxover,r['overflow'])
print(z['browser'],'72 actual BFC height/float/sibling states, normal overflow',normal,'max',maxover,'px, flow-root overflow 0 PASS')

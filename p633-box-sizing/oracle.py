import pathlib,json
z=json.loads((pathlib.Path(__file__).parent/'evidence/geometry.json').read_text());assert len(z['cases'])==144
zeros=0
for c in z['cases']:
 r=c['actual'];d=[r['w'],r['h']];p=r['p'];b=r['b'];z2=2*(p+b);o=[x+z2 for x in d] if r['mode']=='content-box' else [max(x,z2) for x in d];content=[x-z2 for x in o]
 assert r['outer']==r['offset']==o and r['content']==content and r['client']==[x-2*b for x in o]
 if r['mode']=='border-box':zeros+=any(x==0 for x in content)
print(z['browser'],'144 actual border/content/client/offset geometries, overconstrained border-box zero-axis states',zeros,'PASS')

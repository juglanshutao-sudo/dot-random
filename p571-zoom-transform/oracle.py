import pathlib,json
z=json.loads((pathlib.Path(__file__).parent/'evidence/geometry.json').read_text());assert len(z['cases'])==72
maxerr=0;d=[]
for q in z['cases']:
 a=q['actual'];s=a['s'];u={'start':0,'center':.5,'end':1}[a['o']];zmode=a['mode']=='zoom';w,h=80*s,50*s;expected=[0,0,w,h] if zmode else [80*u-w*u,50*u-h*u,w,h]
 sib=w+8 if zmode else 88;outer=[sib+40,max(h,30)] if zmode else [128,50]
 maxerr=max(maxerr,*[abs(x-y) for x,y in zip(a['rect'],expected)],abs(a['siblingX']-sib),*[abs(x-y) for x,y in zip(a['footprint'],outer)])
 assert a['offset']==[80,50]
 if zmode:d.append(a['siblingX']-88)
assert maxerr<.05
print(z['browser'],'72 geometries max error',maxerr,'zoom sibling shift',min(d),max(d),'px, transform sibling shift 0, baseline offset unchanged PASS')

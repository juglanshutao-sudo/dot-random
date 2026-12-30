import pathlib,json,statistics
z=json.loads((pathlib.Path(__file__).parent/'evidence/geometry.json').read_text());assert len(z['cases'])==72
dw=[];dh=[];overflow=0
for r in z['cases']:
 a=r['actual'];e=[a['pw'],a['ph']] if a['cont'] else [a['w'],a['h']];s=a['sibling'];outer=[e[0]+s[0]+8,max(e[1],s[1])] if a['layout']=='grid' else e
 assert a['item']==e and a['outer']==outer and a['child']==[a['w'],a['h']]
 if a['cont']:dw.append(e[0]-a['w']);dh.append(e[1]-a['h']);overflow+=a['w']>e[0] or a['h']>e[1]
print(z['browser'],'72 exact native geometries; signed changes w',min(dw),max(dw),'h',min(dh),max(dh),'contained cases child exceeds item',overflow,'/',len(dw),'PASS')

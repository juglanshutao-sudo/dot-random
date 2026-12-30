import pathlib,json
d=json.loads((pathlib.Path(__file__).parent/'evidence/geometry.json').read_text());assert len(d['cases'])==216
for k in d['cases']:
 po,pi,to,ti,u,l,t=k['input'];z=k['actual'];flags={'stage':True,'outer':po or to!='none','inner':pi or ti!='none'};cb=next(id for id in ['inner','outer','stage'] if flags[id]);assert z['cb']==z['offsetParent']==cb
 r=z['rects'][cb];x0,y0=r['x']+r['border'],r['y']+r['border'];x1,y1=r['x']+r['w']-r['border'],r['y']+r['h']-r['border']
 x=(x0*(100-l)+x1*l)/100 if u=='pct' else x0+l;y=(y0*(100-t)+y1*t)/100 if u=='pct' else y0+t
 assert abs(z['rects']['target']['x']-x)<.03 and abs(z['rects']['target']['y']-y)<.03
print('216 saved states, independently selected nearest ancestor and padding bounds with weighted percentage coordinates PASS')

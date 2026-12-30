import pathlib,json
d=json.loads((pathlib.Path(__file__).parent/'evidence/layout.json').read_text());assert len(d['cases'])==50
for q in d['cases']:
 a=q['atoms'];parent=q['parent'];m=sum(a);n=max(a) if q['wrap'] else m
 for z,wd in zip(q['actual'],[n,m,min(m,max(n,parent))]):
  assert abs(z['width']-wd)<.03
  lines=[[]]
  for item in a:
   if lines[-1] and sum(lines[-1])+item>wd:lines.append([])
   lines[-1].append(item)
  assert z['lines']==len(lines) and z['height']==len(lines)*32
  coords=[(sum(line[:j]),i*32,x) for i,line in enumerate(lines) for j,x in enumerate(line)]
  for c,(x,y,width) in zip(z['children'],coords):assert (c['x'],c['y'],c['w'],c['h'])==(x,y,width,32)
print('50 archived input states: 150 native widths, rows and atomic rects independently reconstructed PASS')

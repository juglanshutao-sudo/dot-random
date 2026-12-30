import pathlib,json,math
z=json.loads((pathlib.Path(__file__).parent/'evidence/geometry.json').read_text());assert len(z['cases'])==54
err=0;shifts=[]
for c in z['cases']:
 a=c['actual'];f=a['f'];assert a['float']==[0,0,f,f] and a['box'][0]==240
 for v in a['rects']:
  y=round((v[1]-a['rects'][0][1])/24)*24
  if y>=f:pred=0
  elif a['mode']!='circle':pred=f
  else:
   r=f/2;nearest=min(max(r,y),y+24);pred=r+math.sqrt(r*r-(nearest-r)**2)
  err=max(err,abs(v[0]-pred))
for i in range(0,54,3):
 a,b,c=[x['actual'] for x in z['cases'][i:i+3]];assert a['rects']==b['rects'];shifts.append(a['rects'][0][0]-c['rects'][0][0]);assert shifts[-1]>0
assert err<1.5
print(z['browser'],'54 native shape states, rectangle and none exact; first line x reduction',min(shifts),max(shifts),'px, circle-band reference max diff',err,'PASS')

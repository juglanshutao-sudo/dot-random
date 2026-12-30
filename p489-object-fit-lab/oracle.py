import pathlib,json
d=json.loads((pathlib.Path(__file__).parent/'evidence/pixels.json').read_text());assert len(d['cases'])==80
for k in d['cases']:
 w,h,fit,x,y=k['input'];c=k['actual'];assert c['rect']=={'w':w,'h':h}
 if fit=='fill':W,H=w,h
 elif fit=='none':W,H=160,100
 else:
  s=min(w/160,h/100) if fit=='contain' else max(w/160,h/100) if fit=='cover' else min(1,w/160,h/100);W,H=160*s,100*s
 X,Y=(w-W)*x/100,(h-H)*y/100
 for i,d in enumerate(k['pixels']):
  a,b=max(0,X+i%2*W/2),max(0,Y+i//2*H/2);j,k2=min(w,X+(i%2+1)*W/2),min(h,Y+(i//2+1)*H/2)
  e=c['geometry']['visible'][i]
  if j<=a or k2<=b:assert d is None and e is None
  else:
   assert all(abs(u-v)<1e-8 for u,v in zip([e['x'],e['y'],e['x']+e['w'],e['y']+e['h']],[a,b,j,k2]))
   if j-a>=3 and k2-b>=3:assert d is not None and all(abs(u-v)<=2 for u,v in zip(d,[a,b,j,k2]))
print('80 archived real screenshot states, 320 color bounds rechecked via independent fit/clip geometry PASS')

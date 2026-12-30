import pathlib,json,math
z=json.loads((pathlib.Path(__file__).parent/'evidence/geometry.json').read_text());assert len(z['cases'])==72
sp=0;normal=0
for x in z['cases']:
 r=x['actual'];n,a,b=r['n'],r['a'],r['b'];col=(240-(n-1)*12)/n;items=r['items'];assert len(items)==a+b+1 and all(len(t['rects'])==1 for t in items)
 h=items[a]['rects'][0];assert h[3]==32
 if r['id']=='all':
  sp+=1;y=24*((a+n-1)//n);total=y+32+24*((b+n-1)//n);assert h==[0,y,240,32] and r['box']==[240,total]
  assert max(t['rects'][0][1]+24 for t in items[:a])<=y and min(t['rects'][0][1] for t in items[a+1:])>=y+32
 else:
  normal+=1;assert abs(h[2]-col)<.03
 for item in items[:a]+items[a+1:]:assert abs(item['rects'][0][2]-col)<.03 and item['rects'][0][3]==24
print(z['browser'],sp,'actual span:all full-width segmented balanced states,',normal,'normal-column states PASS')

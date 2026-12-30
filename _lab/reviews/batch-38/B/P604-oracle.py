import json,math
def check(a):
 f=a['f'];R=f/2;assert a['float']==[0,0,f,f] and a['box'][0]==240
 for x,y,w,h in a['rects']:
  L=round((y-a['rects'][0][1])/24)*24
  if L>=f:expected=0
  elif a['mode']!='circle':expected=f
  else:
   # rightmost circular intersection in vertical line-band; clamp center to line band.
   closest=min(max(R,L),L+24);expected=R+math.sqrt(max(0,R*R-(closest-R)**2))
  assert abs(x-expected)<1.5
if __name__=='__main__':
 r=json.load(open('evidence/geometry.json'))['cases']
 for q in r:check(q['actual'])
 print('PASS',len(r),'archived native shape-outside line-band geometry, independent circle intersection once per text line')

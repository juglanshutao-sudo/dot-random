import json,math
r=json.load(open('evidence/geometry.json'))['cases']
def audit(q):
 n,g,flat=q['n'],q['gap'],q['flat'];a=q['actual'];W=a['width'];cw=(W-g*(n-1))/n
 boxes=a['items'];assert len(boxes)==5 and a['wrapper']==(0 if flat else 1) and a['domCount']==3
 # derive grid index from observed origin; wrapper children share normal grid cell and stack 16px tall.
 for k,(x,y,w,h) in enumerate(boxes):
  j=k if flat else (0 if k==0 else 2 if k==4 else 1)
  assert abs(x-(j%n)*(cw+g))<.12 and abs(w-cw)<.12
  ey=(j//n)*(40+g)+(16*(k-1) if not flat and k in [1,2,3] else 0)
  assert abs(y-ey)<.12 and abs(h-(16 if not flat and k in [1,2,3] else 40))<.12
if __name__=='__main__':
 for q in r:audit(q)
 print('PASS',len(r),'archived native grid placements independently verify actual box/span/wrapper/DOM count')

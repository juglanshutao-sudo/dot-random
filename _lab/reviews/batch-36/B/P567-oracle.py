import json,math,numpy as np
from pathlib import Path
from reference import min_circle
def cert(P,c):
 P=np.array(P,dtype=float);o=np.array([c['x'],c['y']]);r=c['r'];v=P-o;norm=np.linalg.norm(v,axis=1)
 assert norm.max()<=r+1e-7
 if r<1e-10:assert norm.max()<1e-9;return
 # A containing circle is minimum iff center is in convex hull of boundary support.
 # On circle, no open semicircle can contain all support directions; equivalent maximum cyclic angle gap <=pi.
 a=np.sort(np.arctan2(v[abs(norm-r)<1e-7,1],v[abs(norm-r)<1e-7,0]))
 assert len(a)>=2
 gaps=np.diff(np.r_[a,a[0]+2*np.pi]);assert max(gaps)<=np.pi+1e-8,(P,c,max(gaps))
if __name__=='__main__':
 r=json.load(open('evidence/raw.json'));uniq={}
 for q in r:
  for k in ['inc','ex']:cert(q['p'],q[k]['c'])
  assert np.allclose([q['inc']['c'][x]for x in ['x','y','r']],[q['ex']['c'][x]for x in ['x','y','r']],atol=1e-8,rtol=0)
  key=tuple(tuple(x)for x in q['p'])
  uniq[key]=q['ex']['c']
 for i,(key,v) in enumerate(uniq.items()):
  if i%4==0:
   rad,o=min_circle(key);assert np.allclose([*o,rad],[v['x'],v['y'],v['r']],atol=1e-7,rtol=0)
 print('PASS',len(r),'archived runs,',len(uniq),'unique sets; optimal enclosing boundary support angular certificate all circles and subset floating boundary enumeration')

import json,numpy as np
r=json.load(open('evidence/geometry.json'))['cases']
def check(a):
 s=a['s'];z=a['mode']=='zoom';O=np.array([80,50])*{'start':0,'center':.5,'end':1}[a['o']]
 # homogeneous scale about selected origin; zoom changes actual layout rather than transformed paint.
 X=np.array([0.,0.]) if z else O-s*O
 rect=[*X,80*s,50*s]
 layout=[80*s+48,max(50*s,30)]if z else [128,50]
 sib=80*s+8 if z else 88
 assert np.allclose(a['rect'],rect,atol=.05,rtol=0)and np.allclose(a['footprint'],layout,atol=.05,rtol=0)
 assert abs(a['siblingX']-sib)<.05 and a['offset']==[80,50] and abs(float(a['cssZoom'])-(s if z else 1))<1e-7
if __name__=='__main__':
 for q in r:check(q['actual'])
 print('PASS',len(r),'archived native rectangle, origin-based affine scale, sibling/layout/offset, computed zoom')

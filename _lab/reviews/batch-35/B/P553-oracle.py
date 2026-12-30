import json,math
r=json.load(open('evidence/geometry.json'))['cases']
def verify(a):
 n,w,m,one,full=(a[k]for k in ['n','w','mode','one','full'])
 # only anywhere adds min-content opportunities; both emergency wrap forms break in fixed-width lane.
 minimum=one if m=='anywhere' else full
 track=max(minimum,w-56)
 assert abs(a['min']-minimum)<.08 and abs(a['track']-track)<.08
 assert abs(a['sideX']-track-8)<.08 and a['gridWidth']==w
 lines=1 if m=='normal'else math.ceil(n/max(1,int(w/one+1e-6)))
 assert abs(a['fixedHeight']-24*lines)<.01
if __name__=='__main__':
 for z in r:verify(z['actual'])
 print('PASS',len(r),'archived native min-content/track/fixed-height relationships')

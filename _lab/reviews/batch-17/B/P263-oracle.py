import numpy as np,json,gzip,hashlib,csv
from scipy.spatial import ConvexHull
raw=open('evidence/raw.json.gz','rb').read();data=gzip.decompress(raw);ledger=json.load(open('evidence/raw-ledger.json'))
assert len(raw)==ledger['compressedBytes'] and len(data)==ledger['uncompressedBytes'] and hashlib.sha256(data).hexdigest()==ledger['uncompressedSHA256']
rows=json.loads(data);cs=list(csv.DictReader(open('evidence/experiment.csv')));assert len(rows)==len(cs)==54
cross=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
for r,c in zip(rows,cs):
 pts=list(dict.fromkeys(tuple(x) for x in r['pts']));s=sorted(pts);n=len(pts)
 if n<2:expected=s
 elif np.linalg.matrix_rank(np.array(pts)-np.array(pts[0]))<2:expected=[s[0],s[-1]]
 else:
  hull=ConvexHull(pts);expected=sorted(pts[i] for i in hull.vertices)
 assert [list(x) for x in expected]==r['truth'] and r['unique']==n and r['equal']
 # independent sorting merge count, use left and right queues
 def merge(a):
  if len(a)<2:return a,0
  l,c=merge(a[:len(a)//2]);rr,d=merge(a[len(a)//2:]);o=[];count=c+d
  while l and rr:
   count+=1;o.append(l.pop(0) if l[0]<=rr[0] else rr.pop(0))
  return o+l+rr,count
 _,comp=merge(pts)
 turn=0
 if n>=2:
  for p in [s,s[::-1]]:
   h=[]
   for q in p:
    while len(h)>1:
     turn+=1
     if cross(h[-2],h[-1],q)>0:break
     h.pop()
    h.append(q)
 assert (r['mc']['comp'],r['mc']['turn'],r['mc']['tie'])==(comp,turn,0)
 # gift wrap independent order over generator, dynamic current candidate same skip semantics
 h=[];turn=0;tie=0
 if n>=2:
  start=s[0];v=start
  while True:
   h.append(v);q=next(x for x in pts if x!=v)
   for x in pts:
    if x in (v,q):continue
    turn+=1;z=cross(v,q,x)
    if z<0:q=x
    elif z==0:
     tie+=1
     if sum((a-b)**2 for a,b in zip(v,x))>sum((a-b)**2 for a,b in zip(v,q)):q=x
   v=q
   if v==start:break
 else:h=pts
 assert r['jm']['hull']==[list(x) for x in h]
 assert (r['jm']['comp'],r['jm']['turn'],r['jm']['tie'])==(max(0,n-1),turn,tie)
 for x in ['mc','jm']:assert sorted(r[x]['hull'])==[list(z) for z in expected]
 assert int(c['hull'])==len(expected) and int(c['MC_cross'])==r['mc']['turn'] and int(c['JM_cross'])==r['jm']['turn']
print('PASS 54 full point sets independent SciPy Qhull/collinear extrema, actual merge and gift-wrap counters exact, gzip SHA')

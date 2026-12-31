import json,gzip,hashlib,bisect,numpy as np
raw=gzip.open('evidence/raw.json.gz','rb').read();assert hashlib.sha256(raw).hexdigest()==open('evidence/raw-sha256.txt').read().split()[0]
data=json.loads(raw);mx=0
for d in data:
 s=sorted(d['source']);t=sorted(d['target']);n=len(s);m=len(t);eq=[];mat=[]
 for v in d['source']:
  rank=bisect.bisect_right(s,v);eq.append((510*rank+n)//(2*n));q=max(1,(rank*m+n-1)//n);mat.append(t[q-1])
 assert eq==d['equalized'] and mat==d['matched']
 for key,a in [('source',d['source']),('eq',eq),('match',mat)]:
  h=np.bincount(a,minlength=256)/len(a);g=np.bincount(t,minlength=256)/m;D=np.abs(np.cumsum(h)-np.cumsum(g));mref=[np.sum(np.abs(h-g))/2,np.max(D),np.sum(D[:-1])/255,np.count_nonzero(h)]
  diff=max(abs(x-d[key+'Metrics'][k]) for x,k in zip(mref,['tv','ks','w1','levels']));mx=max(mx,diff);assert diff<1e-12
print(len(data),'independent sorted rank / quantile images, all output pixels and target metrics; max',mx)

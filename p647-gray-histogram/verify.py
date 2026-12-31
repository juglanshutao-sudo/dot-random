import gzip,json,hashlib,math,bisect,collections,numpy as np
from pathlib import Path
raw=gzip.decompress(Path('evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/raw-sha256.txt').read_text().strip()
r=json.loads(raw);err=0
for d in r:
 a=d['raw'];n=len(a);s=sorted(a);p=d['p'];lo=s[math.ceil(n*p/100)-1];hi=s[math.ceil(n*(100-p)/100)-1];assert (lo,hi)==(d['lo'],d['hi']);cmin=bisect.bisect_right(s,s[0]);eq=a if cmin==n else [(2*255*(bisect.bisect_right(s,v)-cmin)+(n-cmin))//(2*(n-cmin))for v in a]
 st=a if lo==hi else [(2*255*max(0,min(hi-lo,v-lo))+(hi-lo))//(2*(hi-lo))for v in a];assert eq==d['eq'] and st==d['st'];assert d['clipped']==(0 if lo==hi else sum(v<lo or v>hi for v in a))
 for k,v in [('orig',a),('eq',eq),('st',st)]:
  h=np.bincount(v,minlength=256);prob=h[h>0]/n;vals=[np.mean(v),np.std(v),-sum(prob*np.log2(prob)),int(h[0]+h[-1]),max(v)-min(v),len(set(v))]
  m=d['metrics'][k];target=[m[x]for x in ['mean','sd','entropy','sat','range','levels']];err=max(err,max(abs(np.array(vals)-target)));assert np.allclose(vals,target,rtol=0,atol=1e-10);assert np.array_equal(h,m['hist'])
print('cases',len(r),'pixels each transform total',sum(len(d['raw'])for d in r),'max metrics difference',err)
for d in r:
 if d['n']==64 and d['p']==2:print(d['type'],'range/sd/entropy/saturated',[(k,round(m['sd'],4),round(m['entropy'],4),m['sat'])for k,m in d['metrics'].items()],'stretch clip',d['clipped'])

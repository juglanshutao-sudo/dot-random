from common import *
import numpy as np,gzip
from collections import defaultdict,Counter
p=Path(sys.argv[1]).resolve();assert sha(p)=='2459282a98c68290e6fe434b33f03f3df1903000ee5db44b6881aa990261bd76'
def bounds(row,left,right):
    row=np.array(row);active=np.where(np.any(row!=255,axis=1))[0];assert len(active)
    return max(abs(active[0]-left),abs(active[-1]+1-right))
def tests():
    raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().strip()
    rows=json.loads(raw)['cases'];assert len(rows)==256
    pairs=defaultdict(dict);mix=Counter();maxerr=0
    for r in rows:
        q=r['record'];d=q['dpr'];x=q['x'];w=q['w'];b=q['border'];a=np.array(r['row']);assert a.shape==(64*d,3)
        assert q['left']==10+x and q['width']==w
        assert np.all(a[0]==255) and np.all(a[-1]==255)
        error=bounds(a,d*(10+x),d*(10+x+w));maxerr=max(maxerr,error);assert error<=2
        pairs[(r['viewport'],d,x,w,b)][q['method']]=r['row']
        colors=Counter(map(tuple,a.tolist()));mix[(q['method'],x==0)]+=sum(v for k,v in colors.items()if k not in [(255,255,255),(0,0,0),(192,48,64)])
    diff=sum(q['left']!=q['translate']for q in pairs.values());assert diff==96 and mix[('translate',False)]==280 and sum(v for k,v in mix.items()if k!=('translate',False))==0
    print('PASS',len(rows),'native archived rows SHA and exact RGB stats; max observed edge deviation',maxerr,'differing pairs',diff,'mixed',dict(mix))
if __name__=='__main__':tests()

from common import *
import gzip,base64,numpy as np
p=Path(sys.argv[1]).resolve(); assert sha(p)=='fa82349a842e8f441352c5836101c900038f0a57956fd6c78b41f9f87eb751ca'
palette=np.array([[20,35,65],[240,235,210],[218,75,65],[45,180,180]],dtype=np.uint8)
patterns=np.array([[0,1,0,1,1,0,1,0,0,1,0,1,1,0,1,0],[0,0,0,2,0,0,2,3,0,2,3,3,2,3,3,3],[0,0,1,1,0,0,1,1,2,2,3,3,2,2,3,3]])
def src(p):return palette[patterns[p]].reshape(4,4,3)
def exact(p,s):return np.repeat(np.repeat(src(p),s//4,0),s//4,1)
def metrics(a,p):
    cols,cnt=np.unique(a.reshape(-1,3),axis=0,return_counts=True)
    return len(cols),sum(int(c)for x,c in zip(cols,cnt)if not any(np.array_equal(x,y)for y in src(p).reshape(-1,3)))
def tests():
    raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes())
    assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().strip()
    raw=json.loads(raw);meta=json.loads((p/'evidence/pixels.json').read_text());cases=meta['cases'];assert len(cases)==96==len(raw)
    pairs={};total=0
    for r in cases:
        b=base64.b64decode(raw[r['rawIndex']]);assert hashlib.sha256(b).hexdigest()==r['sha']
        s=r['s'];a=np.frombuffer(b,np.uint8).reshape(s,s,3);u,m=metrics(a,r['p']);assert u==r['unique'] and m==r['mixed'] and s*s-m==r['paletteCount']
        if s==4 or (r['mode']=='pixelated' and s%4==0):assert np.array_equal(a,exact(r['p'],s))
        pairs.setdefault((r['viewport'],r['p'],s),{})[r['mode']]=a;total+=s*s
    print('PASS',len(cases),'raw images',total,'pixels; exact integer nearest and actual mix counts/SHAs; differing auto/pix pairs',sum(not np.array_equal(r['auto'],r['pixelated'])for r in pairs.values()))
if __name__=='__main__':tests()

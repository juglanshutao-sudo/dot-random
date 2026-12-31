import gzip,json,base64,hashlib,numpy as np
from collections import Counter
PAL=[[20,35,65],[240,235,210],[218,75,65],[45,180,180]]
P=[[0,1,0,1,1,0,1,0,0,1,0,1,1,0,1,0],[0,0,0,2,0,0,2,3,0,2,3,3,2,3,3,3],[0,0,1,1,0,0,1,1,2,2,3,3,2,2,3,3]]
def orig(p):
 return np.array(PAL,dtype=np.uint8)[np.array(P[p]).reshape(4,4)]
def check(a,p,s,mode):
 cnt=Counter(map(tuple,a.reshape(-1,3)));pal=set(map(tuple,orig(p).reshape(-1,3)));mixed=sum(n for c,n in cnt.items()if c not in pal)
 if s==4 or mode=='pixelated'and s%4==0:
  ex=np.repeat(np.repeat(orig(p),s//4,axis=0),s//4,axis=1);assert np.array_equal(a,ex)
 return mixed,len(cnt),s*s-mixed
if __name__=='__main__':
 payload=gzip.open('evidence/raw.json.gz','rb').read();assert hashlib.sha256(payload).hexdigest()==open('evidence/raw.sha256').read().strip();raw=[base64.b64decode(x)for x in json.loads(payload)];rs=json.load(open('evidence/pixels.json'))['cases'];assert len(raw)==len(rs)==96
 for r in rs:
  a=raw[r['rawIndex']];assert hashlib.sha256(a).hexdigest()==r['sha'];p,s,m=r['p'],r['s'],r['mode'];assert check(np.frombuffer(a,np.uint8).reshape(s,s,3),p,s,m)==(r['mixed'],r['unique'],r['paletteCount'])
 print('PASS 96 archived native render images hash, independent exact integer nearest replication plus palette/mixed color statistics noninteger (not assumed nearest)')

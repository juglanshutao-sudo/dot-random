from common import *
import numpy as np,gzip,base64
P=[[255,255,255],[0,0,0],[255,0,0],[0,255,0],[0,0,255],[255,255,0],[128,128,128],[37,180,221]]
PAIRS=[[[0,0,0],[255,255,255]],[[28,110,166],[238,218,174]]]
def ref(color,a,p,mode):
 # CSS luminance coverage uses encoded mask RGB with spec weights.
 cov=a if mode=='alpha' else a*np.dot(color,[.2125,.7154,.0721])/255.
 f,b=np.array(PAIRS[p]);rgb=np.floor(f*cov+b*(1-cov)+.5).astype(int)
 return cov,rgb
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='c524e4c08f4e8cde893707e20eb4f22b9767081d1f038d0b0fe7ff3974b7077e'
 blob=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(blob).hexdigest()==(p/'evidence/raw.sha256').read_text().strip();rgb=json.loads(blob)
 data=json.loads((p/'evidence/pixels.json').read_text());cases=data['cases'];assert len(cases)==192
 maxerr=0
 for r in cases:
  a=r['input'];mode=r['mode'];cov,pred=ref(a['color'],a['a'],a['p'],mode)
  assert abs(cov-a['ma' if mode=='alpha' else 'ml'])<1e-12 and np.array_equal(pred,a['ra' if mode=='alpha' else 'rl'])
  raw=base64.b64decode(rgb[r['rawIndex']]);assert hashlib.sha256(raw).hexdigest()==r['sha'];w,h=r['size'];x,y=r['pixel'];actual=np.frombuffer(raw,dtype=np.uint8).reshape(h,w,3)[y,x].astype(int)
  assert np.array_equal(actual,r['actual']);e=np.max(abs(actual-pred));assert e<=3;maxerr=max(maxerr,e)
 print('PASS 192 archived raw RGB actual center pixel hashes and compositing model, max abs channel err',maxerr)

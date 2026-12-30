import sys,json,gzip,hashlib,math,collections
import numpy as np
from pathlib import Path
from common import sha
p=Path(sys.argv[1]).resolve()
# Independent matrix-vector implementation, calculate inverse of published forward transform, not hard-coded inverse constants.
A=np.array([[.4122214708,.5363325363,.0514459929],[.2119034982,.6806995451,.1073969566],[.0883024619,.2817188376,.6299787005]])
B=np.array([[.2104542553,.793617785,-.0040720468],[1.9779984951,-2.428592205,.4505937099],[.0259040371,.7827717662,-.808675766]])
IA=np.linalg.inv(A);IB=np.linalg.inv(B)
def decode(x):return np.array([a/12.92 if a<=.04045 else ((a+.055)/1.055)**2.4 for a in x])
def encode(x):return np.array([12.92*a if a<=.0031308 else 1.055*a**(1/2.4)-.055 for a in x])
def mix(v,space):
    a=np.array(v['a'])/255;b=np.array(v['b'])/255;w=v['w']/100;la=decode(a);lb=decode(b)
    if space=='srgb':encoded=a*w+b*(1-w);lin=decode(encoded)
    else:
        if space=='srgb-linear':lin=la*w+lb*(1-w)
        else:
            q=B@np.cbrt(A@la)*w+B@np.cbrt(A@lb)*(1-w);lin=IA@((IB@q)**3)
        encoded=encode(lin)
    inside=bool(np.min(lin)>=-1e-6 and np.max(lin)<=1+1e-6)
    rgb=np.floor(np.clip(encoded,0,1)*255+.5).astype(int).tolist() if inside else None
    return lin,inside,rgb
def audit(r):
    v=r['v']
    assert [x['space'] for x in r['rows']]==['srgb','srgb-linear','oklab']
    for q,a in zip(r['rows'],r['actual']):
        lin,inside,rgb=mix(v,q['space'])
        assert np.max(abs(np.array(q['linear'])-lin))<1e-6 and q['inGamut']==inside
        if inside:
            assert max(abs(x-y) for x,y in zip(rgb,q['rgb']))<=1 and max(abs(x-y) for x,y in zip(rgb,a))<=2
        else:assert q['rgb'] is None
if __name__=='__main__':
    b=gzip.decompress((p/'evidence/pixels.json.gz').read_bytes());assert hashlib.sha256(b).hexdigest()==(p/'evidence/pixels.sha256').read_text().strip()
    R=json.loads(b)['cases'];assert len(R)==120
    assert len({(r['viewport'],r['v']['hexA'],r['v']['hexB'],r['v']['w']) for r in R})==120
    stats=collections.defaultdict(list);outside=collections.Counter()
    for r in R:
        audit(r)
        for q,a in zip(r['rows'],r['actual']):
            _,inside,rgb=mix(r['v'],q['space'])
            if inside:stats[q['space']].append(max(abs(x-y) for x,y in zip(rgb,a)))
            else:outside[q['space']]+=1
    print('PASS',sha(p),'120 archive SHA and360 actual RGB pixel records, independent matrix inversion OKLab/gamma interpolation, in-gamut counts/max/outs', {k:(len(v),max(v),outside[k]) for k,v in stats.items()})

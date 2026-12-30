import sys,json,math,random,itertools
from pathlib import Path
import mpmath as mp
from common import candidate,sha
p=Path(sys.argv[1]).resolve();mp.mp.dps=60
def oracle(values,R):
    v=[]
    for lat,lon in zip(values[::2],values[1::2]):
        l=mp.mpf(str(lat))*mp.pi/180;q=mp.mpf(str(lon))*mp.pi/180
        v.append([mp.cos(l)*mp.cos(q),mp.cos(l)*mp.sin(q),mp.sin(l)])
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    side=[mp.acos(min(1,max(-1,dot(v[i],v[(i+1)%3])))) for i in range(3)]
    s=sum(side)/2
    # L'Huilier's spherical excess formula, independent of candidate determinant solid angle.
    ex=4*mp.atan(mp.sqrt(mp.tan(s/2)*mp.tan((s-side[0])/2)*mp.tan((s-side[1])/2)*mp.tan((s-side[2])/2)))
    angles=[]
    for i in range(3):
        a=side[i];b=side[(i-1)%3];c=side[(i+1)%3]
        q=(mp.cos(c)-mp.cos(a)*mp.cos(b))/(mp.sin(a)*mp.sin(b))
        angles.append(mp.acos(min(1,max(-1,q))))
    assert abs(sum(angles)-mp.pi-ex)<mp.mpf('1e-45')
    c=[2*mp.mpf(str(R))*mp.sin(x/2) for x in side];h=sum(c)/2;chord=mp.sqrt(h*(h-c[0])*(h-c[1])*(h-c[2]))
    return dict(v=[[float(q) for q in a]for a in v],sides=[float(q) for q in side],angles=[float(q) for q in angles],ex=float(ex),area=float(ex*R*R),chord=float(chord))
if __name__=='__main__':
    rng=random.Random(488)
    cases=[([90,0,0,0,0,90],1),([32,20,33,21,32,22],1000),([-20,-60,35,60,55,-120],.1),([0,0,0,120,1,-120],3),([90,0,0,-180,0,-90],17),([0,0,.01,.02,-.02,.03],10)]
    cases.extend(([rng.uniform(-89,89),rng.uniform(-180,180),rng.uniform(-89,89),rng.uniform(-180,180),rng.uniform(-89,89),rng.uniform(-180,180)],rng.uniform(.1,1000)) for i in range(32))
    actual=candidate(p,'const m=require("./core.js");console.log(JSON.stringify('+json.dumps(cases)+'.map(x=>m.solve(...x))))')
    for (vals,R),r in zip(cases,actual):
        a=oracle(vals,R)
        for k in ('ex','area','chord'):assert math.isclose(a[k],r[k],rel_tol=2e-9,abs_tol=1e-12),(vals,k,a[k],r[k])
        for k in ('sides','angles'):
            assert all(abs(x-y)<1e-10 for x,y in zip(a[k],r[k]))
        assert abs(r['angleEx']-r['ex'])<1e-10
        assert len(r['arc'])==195
        for i in range(3):
            p0=r['v'][i];p1=r['v'][(i+1)%3]
            for j in range(65):
                q=r['arc'][65*i+j];assert abs(math.hypot(*q)-1)<1e-12
                dot=sum(x*y for x,y in zip(p0,q));ang=math.acos(max(-1,min(1,dot)))
                assert abs(ang-r['sides'][i]*j/64)<3e-8
                dot=sum(x*y for x,y in zip(p1,q));ang=math.acos(max(-1,min(1,dot)))
                assert abs(ang-r['sides'][i]*(1-j/64))<3e-8
    invalid=[([0,0,0,90,0,-90],1),([90,0,90,90,0,0],1),([0,0,0,180,60,90],1),([91,0,0,90,10,20],1),([90,0,0,0,0,90],0)]
    assert candidate(p,'const m=require("./core.js");console.log(JSON.stringify('+json.dumps(invalid)+'.map(x=>{try{m.solve(...x);return false}catch{return true}})))')==[True]*len(invalid)
    print('PASS',sha(p),'38 triangles including small/large/poles and radius extremes, 60-digit L’Huilier/spherical cosine law & chord Heron, 7410 normalized arc points and five degenerate/invalid rejections')

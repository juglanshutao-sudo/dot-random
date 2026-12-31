from common import *
import numpy as np
p=Path(sys.argv[1]).resolve(); assert sha(p)=='8e79116bb2b5ac677ed95e084d82ef390a77d1d746b01249d54edcf98068d694'
verts=np.array([[0.,0.],[6.,0.],[2.,4.]])
def ref(x):
    # Divide via affine fraction from signed ratio; verify line intersection by homogeneous geometry.
    pts=np.array([verts[(i+1)%3]+v/(1+v)*(verts[(i+2)%3]-verts[(i+1)%3])for i,v in enumerate(x)])
    A=np.column_stack([verts,np.ones(3)]);D=np.column_stack([pts,np.ones(3)])
    lines=np.cross(A,D);lines/=np.linalg.norm(lines,axis=1)[:,None]
    collinear=abs(np.linalg.det(D))<1e-8
    concurrence=abs(np.linalg.det(lines))<1e-10
    cross=np.cross(lines[0],lines[1]);parallel=concurrence and abs(cross[2])<1e-10
    P=cross[:2]/cross[2] if concurrence and not parallel else None
    return pts,collinear,concurrence and not parallel,parallel,P
def tests():
    rng=random.Random(696);cases=[[1,1,1],[1,-2,-.5],[2,-2,-.25],[1,2,-.5],[2,2,2]]
    for _ in range(200):
        a,b,c=[rng.uniform(-8,8) for i in range(3)]
        if min(abs(a),abs(b),abs(c),abs(a+1),abs(b+1),abs(c+1))<.05:continue
        cases.append([a,b,c])
        for v in [1/(a*b),-1/(a*b)]:
            if abs(v)<20 and min(abs(v),abs(v+1))>=.05:cases.append([a,b,v])
    actual=candidate(p,'const C=require("./core");console.log(JSON.stringify('+json.dumps(cases)+'.map(c=>C.construct(c))))')
    err=0
    for x,r in zip(cases,actual):
        pts,col,conc,parallel,P=ref(x)
        assert (r['collinear'],r['concurrent'],r['parallel'])==(col,conc,parallel),(x,r,(col,conc,parallel))
        assert np.allclose(r['points'],pts,atol=1e-10,rtol=1e-10)
        if P is not None:
            err=max(err,np.max(abs(np.array(r['P'])-P)));assert np.allclose(r['P'],P,atol=1e-8,rtol=1e-9)
        else:assert r['P'] is None
        assert abs(r['product']-np.prod(x))<1e-9
    bad=[[0,2,3],[-1,1,3],[1e-9,2,3]]
    assert candidate(p,'const C=require("./core");console.log(JSON.stringify('+json.dumps(bad)+'.map(c=>C.construct(c))))')==[None]*3
    print('PASS',len(cases),'random/fixed signed triples by independent homogeneous line intersections/determinants; max P diff',err,'degenerate rejects')
if __name__=='__main__':tests()

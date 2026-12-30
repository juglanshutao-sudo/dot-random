"""Independent small-domain reference routines for batch 33."""
import itertools,math, numpy as np
from functools import lru_cache

def tmd(m1,m2,k1,k2,c1,c2,w,force=1):
    # harmonic steady-state dynamic stiffness, forcing primary only
    A=np.array([[k1+k2-w*w*m1+1j*w*(c1+c2), -k2-1j*w*c2],[-k2-1j*w*c2,k2-w*w*m2+1j*w*c2]],complex)
    return np.linalg.solve(A,[force,0])

def logistic(r,x,n):
    v=[x]
    for _ in range(n): v.append(r*v[-1]*(1-v[-1]))
    return v

def bst_brute(weights):
    # Enumerate binary search tree shapes, count weighted search depth.
    @lru_cache(None)
    def tree(lo,hi):
        if lo>=hi:return ((0,()),)
        return tuple((a+b+sum(weights[lo:hi]), (r,L,R)) for r in range(lo,hi) for a,L in tree(lo,r) for b,R in tree(r+1,hi))
    trees=tree(0,len(weights))
    return min(x[0] for x in trees)

def rect_brute(R,C,updates):
    return [[sum(v for a,b,c,d,v in updates if a<=i<=c and b<=j<=d) for j in range(C)] for i in range(R)]

def stabbing_brute(intervals):
    if not intervals:return 0,()
    cand=sorted({z for l,r in intervals for z in (l,r)})
    for k in range(len(cand)+1):
        for a in itertools.combinations(cand,k):
            if all(any(l<=x<=r for x in a) for l,r in intervals):return k,a
    raise AssertionError()

def decode_srgb(x):
    return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
def encode_srgb(x):
    return 12.92*x if x<=.0031308 else 1.055*max(x,0)**(1/2.4)-.055
def srgb_to_oklab(rgb):
    lms=np.array([[.4122214708,.5363325363,.0514459929],[.2119034982,.6806995451,.1073969566],[.0883024619,.2817188376,.6299787005]]) @ np.array([decode_srgb(x) for x in rgb])
    return np.array([[.2104542553,.793617785,-.0040720468],[1.9779984951,-2.428592205,.4505937099],[.0259040371,.7827717662,-.808675766]]) @ np.cbrt(lms)
def oklab_to_srgb(lab):
    lms=(np.array([[1,.3963377774,.2158037573],[1,-.1055613458,-.0638541728],[1,-.0894841775,-1.291485548]])@lab)**3
    rgb=np.array([[4.0767416621,-3.3077115913,.2309699292],[-1.2684380046,2.6097574011,-.3413193965],[-.0041960863,-.7034186147,1.707614701]])@lms
    return np.array([encode_srgb(x) for x in rgb])

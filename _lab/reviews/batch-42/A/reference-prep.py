"""Independent mathematical references; adapters added after source freeze."""
from math import *
import scipy.special as sp
import numpy as np

def pendulum_period(theta):
    """Dimensionless T / sqrt(L/g); amplitude radians, 0 <= amplitude < pi."""
    return 4*sp.ellipk(sin(theta/2)**2)
def pendulum_series(theta,order):
    coeff=[1,1/16,11/3072,173/737280,22931/1321205760,1319183/951268147200]
    return 2*pi*sum(coeff[i]*theta**(2*i) for i in range(order+1))
def gradient_reference(field):
    from scipy.signal import correlate2d
    # positive image-coordinate derivatives, valid interior, normalized ramp response
    S=np.array([[-1,0,1],[-2,0,2],[-1,0,1]])/8
    C=np.array([[-3,0,3],[-10,0,10],[-3,0,3]])/32
    return [(correlate2d(field,k,mode='valid'),correlate2d(field,k.T,mode='valid')) for k in (S,C)]
def angular_error(gx,gy,gx_ref,gy_ref):
    return np.abs(np.arctan2(gx*gy_ref-gy*gx_ref,gx*gx_ref+gy*gy_ref))
def countmin_reference(data,bucket_map,width,depth,conservative=False):
    rows=np.zeros((depth,width),dtype=np.int64)
    for key,delta in data:
        assert delta>=0
        idx=bucket_map(key)
        before=rows[np.arange(depth),idx]
        # Standard weighted conservative increment, assuming nonnegative update.
        after=np.maximum(before,before.min()+delta) if conservative else before+delta
        rows[np.arange(depth),idx]=after
    return rows
def exp_reference(x,y):
    return complex(exp(x)*cos(y),exp(x)*sin(y))

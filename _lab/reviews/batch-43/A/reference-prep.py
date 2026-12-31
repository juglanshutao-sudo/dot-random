from math import *
import numpy as np
from scipy.linalg import hadamard
from scipy.fft import dctn,idctn

def wave(k,h,g=9.81):
    """Finite-depth surface gravity wave, no capillary/current, SI units."""
    w=sqrt(g*k*tanh(k*h)); c=w/k
    x=2*k*h
    cg=c*(1+x/sinh(x))/2 if x<710 else c/2
    return w,c,cg,sqrt(g*h),sqrt(g/k)

def haar_basis(n):
    """Orthonormal Haar basis, lowpass followed by increasing scales."""
    assert n>0 and n&(n-1)==0
    rows=[np.ones(n)/sqrt(n)]
    segments=1
    while segments<n:
        width=n//segments
        for j in range(segments):
            row=np.zeros(n);i=j*width
            row[i:i+width//2]=1/sqrt(width)
            row[i+width//2:i+width]=-1/sqrt(width)
            rows.append(row)
        segments*=2
    return np.array(rows)

def top_budget(c,k):
    c=c.copy().ravel();i=np.argsort(-np.abs(c),kind='stable')
    c[i[k:]]=0
    return c

def triangle_reference(points):
    A,B,C=np.array(points,dtype=float)
    O=np.linalg.solve(2*np.stack([B-A,C-A]),[B@B-A@A,C@C-A@A])
    H=A+B+C-2*O; G=(A+B+C)/3; N=(O+H)/2
    R=np.linalg.norm(A-O)
    return O,H,G,N,R,R/2

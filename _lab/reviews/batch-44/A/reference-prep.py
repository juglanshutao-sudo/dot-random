from math import *
import numpy as np
from scipy.special import j1,j0
from scipy.integrate import quad

def airy(u):
    return 1.0 if u==0 else (2*j1(u)/u)**2

def airy_radial_quadrature(u):
    v=2*quad(lambda r:r*j0(u*r),0,1,epsabs=1e-13)[0]
    return v*v

def kernel_variance(kernel):
    kernel=np.array(kernel,dtype=float)
    x=np.arange(len(kernel))-(len(kernel)-1)/2
    mean=np.sum(kernel*x)/np.sum(kernel)
    return np.sum(kernel*(x-mean)**2)/np.sum(kernel)

def repeated_box(radii):
    h=np.array([1.])
    for r in radii:h=np.convolve(h,np.ones(2*r+1)/(2*r+1))
    return h

def cache_fifo(seq,cap):
    cache=[]
    hits=[]
    for x in seq:
        hit=x in cache;hits.append(hit)
        if not hit:
            if len(cache)==cap:cache.pop(0)
            cache.append(x)
    return hits

def cache_lru(seq,cap):
    last={};hits=[]
    for t,x in enumerate(seq):
        hit=x in last;hits.append(hit)
        if not hit and len(last)==cap:del last[min(last,key=last.get)]
        last[x]=t
    return hits

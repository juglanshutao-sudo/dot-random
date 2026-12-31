import numpy as np
def hist256(tile):return np.count_nonzero(np.asarray(tile).reshape(-1,1)==np.arange(256)[None,:],axis=0)
def clip_redistribute(h,limit):
 excess=np.maximum(np.asarray(h)-limit,0).sum();h=np.minimum(h,limit)
 whole,rem=divmod(int(excess),len(h));h=h+whole
 # distribution details are algorithm dependent; this baseline redistributes extras starting from zero.
 h[:rem]+=1
 return h

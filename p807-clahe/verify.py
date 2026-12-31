import numpy as np,json,gzip,hashlib,math
raw=gzip.open('evidence/raw.json.gz','rb').read();assert hashlib.sha256(raw).hexdigest()==open('evidence/raw-sha256.txt').read().split()[0]
data=json.loads(raw);mx=0;ties=0
def calculate(im,g,f):
 size=48//g;T=[]
 for y in range(g):
  for x in range(g):
   h=np.bincount(im[y*size:(y+1)*size,x*size:(x+1)*size].ravel(),minlength=256);L=math.ceil(f*size**2/256);r=np.minimum(h,L);ex=int((h-r).sum())
   while ex:
    eligible=np.where(r<L)[0]
    if ex>=len(eligible):r[eligible]+=1;ex-=len(eligible)
    else:
     # integer midpoint indices
     inds=eligible[((2*np.arange(ex)+1)*len(eligible))//(2*ex)];r[inds]+=1;ex=0
   T.append((h,r,L,255*np.cumsum(r)/size**2))
 # Independent positive triangular basis as integer distances; border normalization.
 D=2*size;ref=np.empty((48,48),np.int64)
 for y in range(48):
  wy=np.maximum(0,D-np.abs((2*y+1)-(2*np.arange(g)+1)*size))
  for x in range(48):
   wx=np.maximum(0,D-np.abs((2*x+1)-(2*np.arange(g)+1)*size));v=im[y,x];num=sum(int(wy[j])*int(wx[i])*int(T[j*g+i][1][:v+1].sum()) for j in range(g) for i in range(g));den=int(wy.sum())*int(wx.sum())*size**2;ref[y,x]=(510*num+den)//(2*den)
 return T,ref
for e in data:
 for src,out in [('image','clahe'),('clean','claheClean')]:
  im=np.asarray(e[src],int).reshape(48,48);t,ref=calculate(im,e['grid'],e['factor']);actual=np.asarray(e[out]).reshape(48,48)
  assert np.array_equal(ref,actual)
  if src=='image':
   for j,(h,r,L,l) in enumerate(t):
    d=e['tiles'][j];assert h.tolist()==d['hist'] and r.tolist()==d['red'] and L==d['limit'] and np.max(np.abs(l-d['lut']))<1e-12
  g=(510*np.cumsum(np.bincount(im.ravel(),minlength=256))+im.size)//(2*im.size);key='global' if src=='image' else 'globalClean';assert np.array_equal(g[im],np.asarray(e[key]).reshape(48,48))
print(len(data),'direct clipped histograms, independent integer triangular center basis, exact all output pixels')

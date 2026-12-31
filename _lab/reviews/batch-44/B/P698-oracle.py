import gzip,json,hashlib,numpy as np
def ref(a):
 raw=a['raw'];x,y,w,h=[raw[k]for k in ['x','y','width','height']];q=a['attrs']
 if a['pu']=='bbox':dx=q['dx']*w
 else:dx=q['dx']
 if a['fu']=='bbox':rx=x+q['x']*w;ry=y+q['y']*h;rw=q['ww']*w;rh=q['hh']*h
 else:rx,ry,rw,rh=[q[k]for k in ['x','y','ww','hh']]
 L,T,R,B=[max(x+dx,rx),max(y,ry),min(x+dx+w,rx+rw),min(y+h,ry+rh)]
 X,Y=np.meshgrid(np.arange(200)+.5,np.arange(100)+.5);mask=(X>=L)&(X<R)&(Y>=T)&(Y<B)
 return [L,T,R,B],mask
def check(a,mask):
 b,ex=ref(a);assert b==a['expected'] and np.array_equal(mask,ex),(a,b,np.sum(mask!=ex))
 return b,int(ex.sum())
if __name__=='__main__':
 raw=gzip.open('evidence/raw.json.gz','rb').read();assert hashlib.sha256(raw).hexdigest()==open('evidence/raw.sha256').read().strip();rs=json.loads(raw)['cases'];assert len(rs)==48;k=0
 for r in rs:
  mask=np.frombuffer(r['mask'].encode(),dtype=np.uint8).reshape(100,200)==49;b,n=check(r['actual'],mask);assert b==r['bbox'];k+=n
 print('PASS 48 raw hashed actual SVG offset/clipping masks; independent affine bbox/user coordinates and pixel-center intersection exact across 960000 raw pixel classifications, fill pixels',k)

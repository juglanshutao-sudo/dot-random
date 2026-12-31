import gzip,hashlib,base64,json,numpy as np
def expected(box,r):
 x,y,w,h=[box[k] for k in ['x','y','w','h']]
 bbox=r['u']=='objectBoundingBox';cont=r['c']=='objectBoundingBox';px,py=(w/4,h/2) if bbox else(20,20);mw,mh=(w*.075,h*.25)if cont else(6,10);ox,oy=(x,y)if bbox else(0,0)
 # use floor index rather than modulo; per-axis interior center pixel membership.
 xx=np.arange(x+1,x+w-1)+.5;yy=np.arange(y+1,y+h-1)+.5
 X=xx-ox-np.floor((xx-ox)/px)*px;Y=yy-oy-np.floor((yy-oy)/py)*py
 return np.outer(Y<mh,X<mw)
def check(im,box,r):
 x,y,w,h=[box[k]for k in ['x','y','w','h']];a=im[y+1:y+h-1,x+1:x+w-1,0]<100;ex=expected(box,r);assert np.array_equal(a,ex),(box,r,np.sum(a!=ex));return int(ex.size)
if __name__=='__main__':
 blob=gzip.open('evidence/raw.json.gz','rb').read();assert hashlib.sha256(blob).hexdigest()==open('evidence/raw.sha256').read().strip();raw=[base64.b64decode(s)for s in json.loads(blob)];cases=json.load(open('evidence/pixels.json'))['cases'];assert len(cases)==64 and len(raw)==32;n=0
 for c in cases:
  a=raw[c['rawIndex']];assert hashlib.sha256(a).hexdigest()==c['sha'];w,h=c['size'];r=c['r'];assert r['unit']==(2 if r['u']=='objectBoundingBox' else 1)and r['contentUnit']==(2 if r['c']=='objectBoundingBox' else 1);k=check(np.frombuffer(a,np.uint8).reshape(h,w,3),c['box'],r);assert k==c['count'] and c['mismatch']==0;n+=k
 print('PASS 64 archived SVG rectangle cases, 32 exact hash images,',n,'interior pixels independent tile index and motif calculation, no mismatch')

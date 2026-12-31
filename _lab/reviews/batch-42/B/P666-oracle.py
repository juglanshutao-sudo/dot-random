import gzip,json,base64,hashlib,numpy as np,math
def check(a,L,w,c):
 assert np.all((a.max(axis=2)-a.min(axis=2))<=1)
 red=a[:,:,0];y,x=np.where(red<128);bbox=[int(x.min()),int(y.min()),int(x.max()+1),int(y.max()+1)]if len(x)else None
 solid=w/2;ext=0 if c=='butt'else solid;expected=[60-ext,30-solid,60+L+ext,30+solid]if L or c!='butt'else None
 area=float(np.sum(255-red,dtype=np.int64)/255);target=L*w+(0 if c=='butt'else w*w if c=='square'else math.pi*solid**2)
 assert bbox==expected and abs(area-target)<(1e-8 if c!='round'else max(4,target*.02)),(L,w,c,area,target,bbox,expected)
 return dict(bbox=bbox,area=area,thresholdPixels=len(x))
if __name__=='__main__':
 payload=gzip.open('evidence/raw.json.gz','rb').read();assert hashlib.sha256(payload).hexdigest()==open('evidence/raw.sha256').read().strip();raw=[base64.b64decode(s)for s in json.loads(payload)];cases=json.load(open('evidence/pixels.json'))['cases'];assert len(cases)==len(raw)==54
 for r in cases:
  a=raw[r['rawIndex']];assert hashlib.sha256(a).hexdigest()==r['sha'];W,H=r['size'];ex=check(np.frombuffer(a,np.uint8).reshape(H,W,3),r['L'],r['w'],r['cap']);assert ex==r['actual']
 print('PASS 54 raw hashed native SVG captures; independent pixel threshold bounds, coverage sum and stroke geometry including zero-length caps')

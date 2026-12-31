from common import *
import numpy as np,gzip,base64
def expected(s,mode,dx,w,h):
 yy,xx=np.indices((h,w));x=xx-(8+dx);y=yy-20
 box=(x>=0)&(x<80)&(y>=0)&(y<60)
 if mode=='box' or s=='solid':return box
 if s=='bars':return (((x>=8)&(x<24))|((x>=56)&(x<72)))&(y>=8)&(y<52)
 outer=(x>=8)&(x<72)&(y>=6)&(y<54);inner=(x>=24)&(x<56)&(y>=18)&(y<42)
 return outer&~inner
def stats(im,s,dx,blur,mode):
 h,w,_=im.shape;mask=expected(s,mode,dx,w,h);area=int(mask.sum());im=im.astype(int);v=255-im[:,:,0];region=v[:,90:];assert np.max(np.ptp(im[:,90:],axis=2))<=1
 y,x=np.where(region>=5);x+=90;count=len(x);bbox=[int(x.min()),int(y.min()),int(x.max()+1),int(y.max()+1)];dark=int(region.sum())
 if blur==0:
  assert np.array_equal(v[:,90:]>=5,mask[:,90:]);assert dark==255*area and count==area
 else:
  assert count>area and .88*area*255<dark<1.1*area*255
 return count,bbox,dark,area
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='3f14a249fe0edf79f8ce67057785d0f3888fd271425bba652da03af7e502b710';blob=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(blob).hexdigest()==(p/'evidence/raw.sha256').read_text().strip();raw=json.loads(blob)
 data=json.loads((p/'evidence/pixels.json').read_text());cases=data['cases'];assert len(cases)==48
 for c in cases:
  b=base64.b64decode(raw[c['rawIndex']]);assert hashlib.sha256(b).hexdigest()==c['sha'];w,h=c['size'];im=np.frombuffer(b,dtype=np.uint8).reshape(h,w,3)
  assert stats(im,c['s'],c['dx'],c['blur'],c['mode'])==(c['count'],c['bbox'],c['dark'],c['expectedArea'])
 print('PASS 48 archive screenshot hashes and independent exact spatial binary masks, blur count/bbox/darkness')

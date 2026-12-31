import pathlib,sys,json,subprocess,math,gzip,hashlib,numpy as np
from scipy.signal import correlate2d
from scipy.ndimage import label
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);freeze(p,sys.argv[2]);raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0]
data=json.loads(raw)
def check(e):
 a=np.array(e['image']).reshape(40,40);k=np.array([1,4,6,4,1]);smooth=np.zeros_like(a,float);smooth[2:-2,2:-2]=correlate2d(a,np.outer(k,k),mode='valid')/256
 gx=np.zeros((40,40));gy=gx.copy();X=np.array([[-1,0,1],[-2,0,2],[-1,0,1]])
 gx[3:-3,3:-3]=correlate2d(smooth[2:-2,2:-2],X,mode='valid')/(8*255)
 gy[3:-3,3:-3]=correlate2d(smooth[2:-2,2:-2],X.T,mode='valid')/(8*255)
 for v,name in [(smooth,'smooth'),(gx,'gx'),(gy,'gy')]:assert np.allclose(v.ravel(),e[name],atol=1e-15)
 dx=np.rint(gx*(8*255*256)).astype(np.int64);dy=np.rint(gy*(8*255*256)).astype(np.int64);sq=dx*dx+dy*dy;nms=np.zeros((40,40));directions=[(0,1),(1,1),(1,0),(1,-1)]
 for y in range(4,36):
  for x in range(4,36):
   if sq[y,x]<=0:continue
   ang=math.degrees(math.atan2(dy[y,x],dx[y,x]))%180;sy,sx=directions[int((ang+22.5)//45)%4]
   if sq[y,x]>=sq[y-sy,x-sx] and sq[y,x]>sq[y+sy,x+sx]:nms[y,x]=math.sqrt(sq[y,x])/(8*255*256)
 assert np.allclose(nms.ravel(),e['nms'],atol=1e-12),(e['shape'],e['noise'],e['high'],np.sum(abs(nms.ravel()-e['nms'])>1e-12))
 strong=(nms>0)&(nms>=e['high']);weak=(nms>0)&(nms>=e['low']);labs,n=label(weak,structure=np.ones((3,3),int));linked=np.isin(labs,np.unique(labs[strong]))&(labs!=0)
 assert np.array_equal(strong.ravel(),e['highMask']) and np.array_equal(linked.ravel(),e['linked'])
 for mask,key in [(strong,'highMetrics'),(linked,'linkedMetrics')]:
  y,x=np.where(mask);truth=np.array(e['truth']);shape=e['shape']
  dist=abs(x-19.5) if shape=='step' else abs(np.hypot(x-19.5,y-19.5)-12) if shape=='circle' else abs(x-19.5-.6*(y-19.5))/math.sqrt(1.36)
  near=int(np.sum(dist<=1.5));count=len(x)
  covered=sum(any(math.hypot(tx-xx,ty-yy)<=1.5 for xx,yy in zip(x,y)) for tx,ty in truth)
  m=e[key];assert m['count']==count and m['near']==near and m['far']==count-near and abs(m['coverage']-covered/len(truth))<1e-12
for e in data:check(e)
for shape,noise,high in [('step',.037,.235),('circle',.091,.195),('slant',.21,.38)]:
 e=json.loads(subprocess.check_output(['node','-e',f'console.log(JSON.stringify(require({json.dumps(str(p/"core.js"))}).experiment("{shape}",{noise},{high})))']));check(e)
print('archive',len(data),'fresh 3 independent scipy correlation + connected-component labels PASS',flush=True)
def exercise(page,w):
 page.select_option('#shape',index=1);page.select_option('#noise',index=1);page.select_option('#high',index=0)
 with page.expect_download() as d:page.click('#download')
 e=json.loads(pathlib.Path(d.value.path()).read_bytes());check(e)
 return (e['shape'],e['noise'],e['high'],e['highMetrics']['count'],e['linkedMetrics']['count'])
browsers(p,exercise)

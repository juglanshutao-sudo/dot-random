import pathlib,sys,json,gzip,hashlib,math,subprocess,numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from common import freeze,browsers
p=pathlib.Path(sys.argv[1]);freeze(p,sys.argv[2]);raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw-sha256.txt').read_text().split()[0];data=json.loads(raw)
def check(e):
 a=np.array(e['image']).reshape(33,33);truth=np.array(e['clean']).reshape(33,33);s,r=e['sigma'],e['range'];R=math.ceil(3*s);w=2*R+1;t=np.arange(-R,R+1)
 kernel=np.exp(-(t[:,None]**2+t[None,:]**2)/(2*s*s));wind=sliding_window_view(np.pad(a,R,constant_values=0),(w,w));valid=sliding_window_view(np.pad(np.ones_like(a),R,constant_values=0),(w,w))
 G=kernel[None,None,:,:]*valid
 B=G*np.exp(-(wind-a[:,:,None,None])**2/(2*r*r))
 filt=[a,np.sum(wind*G,axis=(2,3))/np.sum(G,axis=(2,3)),np.sum(wind*B,axis=(2,3))/np.sum(B,axis=(2,3))]
 assert np.allclose(filt[1].ravel(),e['gaussian'],atol=1e-12)
 assert np.allclose(filt[2].ravel(),e['bilateral'],atol=1e-12)
 # independent flat mask via any unequal neighboring truth in 3x3, edge pair mask
 p0=np.pad(truth,1,mode='edge');flat=np.all(sliding_window_view(p0,(3,3))==truth[:,:,None,None],axis=(2,3))
 h=truth[:,1:]!=truth[:,:-1];v=truth[1:,:]!=truth[:-1,:]
 for z,k in zip(filt,['inputMetrics','gaussianMetrics','bilateralMetrics']):
  m=e[k];diff=(z-truth)**2;edge=np.r_[abs(z[:,1:]-z[:,:-1])[h],abs(z[1:,:]-z[:-1,:])[v]]
  assert m['flatN']==int(flat.sum()) and m['edgeN']==len(edge)
  assert np.allclose([m['rmse'],m['flatRmse'],m['edgeContrast']],[np.sqrt(diff.mean()),np.sqrt(diff[flat].mean()),edge.mean()],atol=1e-12)
for e in data:check(e)
for sh,noise,s,r in [('step',.081,1.33,.091),('box',.19,1.63,.22)]:
 e=json.loads(subprocess.check_output(['node','-e',f'console.log(JSON.stringify(require({json.dumps(str(p/"core.js"))}).experiment("{sh}",{noise},{s},{r})))']));check(e)
print('archive',len(data),'fresh2 vectorized windows/metrics verified',flush=True)
def exercise(page,w):
 page.select_option('#shape',index=1);page.select_option('#noise',index=2);page.select_option('#sigma',index=1);page.select_option('#range',index=1)
 with page.expect_download() as d:page.click('#download')
 e=json.loads(pathlib.Path(d.value.path()).read_bytes());check(e);return (e['shape'],e['noise'],e['sigma'],e['range'],e['gaussianMetrics']['rmse'],e['bilateralMetrics']['rmse'])
if '--oracle-only' not in sys.argv:browsers(p,exercise)

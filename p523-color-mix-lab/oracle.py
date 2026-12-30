import numpy as np, pathlib,json,gzip,hashlib,math,collections
# Independent conversion through D65 XYZ (CSS Color 4 reference matrices), not the author's direct linearRGB-to-LMS matrix.
RGB_XYZ=np.array([[506752/1228815,87881/245763,12673/70218],[87098/409605,175762/245763,12673/175545],[7918/409605,87881/737289,1001167/1053270]])
XYZ_LMS=np.array([[.819022437996703,.3619062600528904,-.1288737815209879],[.0329836539323885,.9292868615863434,.0361446663506424],[.0481771893596242,.2642395317527308,.6335478284694309]])
LMS_OK=np.array([[.2104542553,.793617785,-.0040720468],[1.9779984951,-2.428592205,.4505937099],[.0259040371,.7827717662,-.808675766]])
def decode(x):return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
def encode(x):return 12.92*x if x<=.0031308 else 1.055*x**(1/2.4)-.055
def interp(a,b,w):return a*w+b*(1-w)
def predict(v,space):
 a=np.array(v['a'])/255;b=np.array(v['b'])/255;la=np.array([decode(x) for x in a]);lb=np.array([decode(x) for x in b]);w=v['w']/100
 if space=='srgb':enc=interp(a,b,w);lin=np.array([decode(x) for x in enc])
 else:
  if space=='srgb-linear':lin=interp(la,lb,w)
  else:
   conv=lambda x:LMS_OK@np.cbrt(XYZ_LMS@RGB_XYZ@x)
   ok=interp(conv(la),conv(lb),w);lin=np.linalg.inv(RGB_XYZ)@np.linalg.inv(XYZ_LMS)@(np.linalg.inv(LMS_OK)@ok)**3
  enc=np.array([encode(x) for x in lin])
 inside=bool(np.min(lin)>=-1e-6 and np.max(lin)<=1+1e-6);rgb=[math.floor(255*max(0,min(1,x))+.5) for x in enc] if inside else None
 return lin,inside,rgb
def verify(k):
 for r,actual in zip(k['rows'],k['actual']):
  lin,inside,rgb=predict(k['v'],r['space']);assert np.max(np.abs(lin-np.array(r['linear'])))<.00001 and inside==r['inGamut']
  if inside:assert max(abs(a-b) for a,b in zip(rgb,r['rgb']))<=1 and max(abs(a-b) for a,b in zip(actual,rgb))<=2,(k,r,actual,rgb)
  else:assert r['rgb'] is None
def summary(rows):
 stats=collections.defaultdict(list);outside=collections.Counter();diff=collections.defaultdict(list)
 for k in rows:
  for r,a in zip(k['rows'],k['actual']):
   _,inside,rgb=predict(k['v'],r['space'])
   if inside:stats[r['space']].append(max(abs(x-y) for x,y in zip(a,rgb)))
   else:outside[r['space']]+=1
  for idx,s in [(1,'srgb-linear'),(2,'oklab')]:
   if k['rows'][idx]['inGamut']:diff[s].append(max(abs(x-y) for x,y in zip(k['actual'][0],k['actual'][idx])))
 for s in ['srgb','srgb-linear','oklab']:
  v=stats[s];print(s,'in-gamut samples',len(v),'excluded outside',outside[s],'max abs level error',max(v),'mean channel-max error',round(sum(v)/len(v),4))
 for s,v in diff.items():print(s,'vs srgb actual in-gamut average max channel difference',round(sum(v)/len(v),4),'max',max(v),'nonzero',sum(x>0 for x in v),'n',len(v))
if __name__=='__main__':
 p=pathlib.Path(__file__).parent/'evidence';raw=gzip.decompress((p/'pixels.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'pixels.sha256').read_text().strip();d=json.loads(raw)
 assert len(d['cases'])==120
 for k in d['cases']:verify(k)
 summary(d['cases']);print('120 archived native cases / 360 color-mix pixels; independent XYZ-based color conversion and in-gamut comparison PASS')

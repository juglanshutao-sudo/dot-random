import json,gzip,hashlib,base64,numpy as np
pairs=[([0,0,0],[255,255,255]),([28,110,166],[238,218,174])]
def expected(c,a,p,mode):
 f,b=map(np.array,pairs[p]);k=a if mode=='alpha'else a*np.dot(c,[.2125,.7154,.0721])/255
 return k,np.floor(f*k+b*(1-k)+.5)
if __name__=='__main__':
 rows=json.load(open('evidence/pixels.json'))['cases'];raw=gzip.open('evidence/raw.json.gz','rb').read();assert hashlib.sha256(raw).hexdigest()==open('evidence/raw.sha256').read().strip();images=[base64.b64decode(x)for x in json.loads(raw)];errors=[]
 for q in rows:
  x=q['input'];k,ref=expected(x['color'],x['a'],x['p'],q['mode']);assert abs(k-x['ma'if q['mode']=='alpha'else'ml'])<1e-12
  assert np.array_equal(ref,x['ra'if q['mode']=='alpha'else'rl'])
  z=images[q['rawIndex']];assert hashlib.sha256(z).hexdigest()==q['sha'];W,H=q['size'];X,Y=q['pixel']
  actual=np.frombuffer(z,np.uint8).reshape(H,W,3)[Y,X];assert np.array_equal(actual,q['actual']);err=max(abs(actual.astype(float)-ref));assert err<=3;errors.append(err)
 print('PASS',len(rows),'archived actual RGB pixel reads, raw hash checks and independent alpha/luminance compositing; max error',max(errors))

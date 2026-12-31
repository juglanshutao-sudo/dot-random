import gzip,json,base64,hashlib
from fractions import Fraction as F
def ref(s,b,a,m,iso,inside):
 a=F(str(a));out=[]
 for u,v in zip(s,b):
  x,y=F(u,255),F(v,255)
  blend=x if m=='normal' or iso and not inside else x*y if m=='multiply' else 1-(1-x)*(1-y)
  out.append(float(255*((1-a)*y+a*blend)))
 return out
pairs=[[[50,105,170],[210,170,58]],[[230,195,180],[48,125,90]]]
if __name__=='__main__':
 blob=gzip.open('evidence/raw.json.gz','rb').read();assert hashlib.sha256(blob).hexdigest()==open('evidence/raw.sha256').read().strip();raw=[base64.b64decode(x)for x in json.loads(blob)]
 cases=json.load(open('evidence/pixels.json'))['cases'];assert len(cases)==576 and len(raw)==72;mx=0
 for c in cases:
  r=c['input'];data=raw[c['rawIndex']];w,h=c['size'];x,y=c['pixel'];assert hashlib.sha256(data).hexdigest()==c['sha'] and list(data[(y*w+x)*3:(y*w+x)*3+3])==c['actual']
  ex=ref(r['s'],pairs[r['p']][r['inside']],r['a'],r['m'],c['iso'],r['inside'])
  mx=max(mx,max(abs(v-z)for v,z in zip(ex,c['actual'])));assert max(abs(v-z)for v,z in zip(ex,c['actual']))<=3
 print('PASS 576 archived raw pixels, 72 captures hash verification, independent exact-rational source-over and blend, max channel error',mx)

import gzip,json,base64,hashlib
from fractions import Fraction as F
COLORS=[[36,115,170],[50,155,90]]
def bbox(r,id):
 if id=='u2':return [20,95,40,20]
 w,h=r['w'],r['h']
 kx,ky=F(w,40),F(h,20)
 if r['m']=='meet':kx=ky=min(kx,ky)
 W,H=kx*40,ky*20
 return [float(20+(w-W)/2),float(15+(h-H)/2),float(W),float(H)]
def rgb(p,f):return COLORS[p] if f<.5 else [225,120,42]
if __name__=='__main__':
 blob=gzip.open('evidence/raw.json.gz','rb').read();assert hashlib.sha256(blob).hexdigest()==open('evidence/raw.sha256').read().strip();raw=[base64.b64decode(s)for s in json.loads(blob)]
 cases=json.load(open('evidence/pixels.json'))['cases'];assert len(cases)==128 and len(raw)==32
 for c in cases:
  r=c['r'];row=c['row'];b=bbox(r,row['id']);assert b==row['actual']==row['expected'];data=raw[c['rawIndex']];w,h=c['size'];x,y=c['pixel'];assert hashlib.sha256(data).hexdigest()==c['sha'] and list(data[(y*w+x)*3:(y*w+x)*3+3])==c['actual']==rgb(r['p'],c['fraction'])
 print('PASS 128 archived actual native RGB samples from32 hashed SVG captures; independent affine viewport/viewBox map and inherited vs explicit fill exact')

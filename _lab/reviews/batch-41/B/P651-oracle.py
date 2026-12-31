import gzip,json,base64,hashlib
from fractions import Fraction as F
PALETTES=[[[245,45,45],[40,90,230],[255,255,255]],[[40,195,205],[240,145,30],[30,40,65]],[[255,255,255],[0,0,0],[190,140,215]]]
def ref(p,a,mode,z):
 A,B,C=PALETTES[p];a=F(str(a));q=1-a
 weights={'background':[0,0,1], 'A':[a,0,q], 'B':[0,a,q], 'overlap':[0,a,q] if mode=='group' else [a*q,a,q*q]}[z]
 return [float(sum(c[i]*weights[j]for j,c in enumerate([A,B,C])))for i in range(3)]
if __name__=='__main__':
 blob=gzip.open('evidence/raw.json.gz','rb').read();assert hashlib.sha256(blob).hexdigest()==open('evidence/raw.sha256').read().strip();raw=[base64.b64decode(x)for x in json.loads(blob)]
 cases=json.load(open('evidence/pixels.json'))['cases'];assert len(cases)==192 and len(raw)==48;mx=0
 for c in cases:
  r=c['input'];data=raw[c['rawIndex']];w,h=c['size'];x,y=c['pixel'];assert hashlib.sha256(data).hexdigest()==c['sha'] and list(data[(y*w+x)*3:(y*w+x)*3+3])==c['actual']
  ex=ref(r['p'],r['a'],c['mode'],r['z']);mx=max(mx,max(abs(a-b)for a,b in zip(c['actual'],ex)));assert max(abs(a-b)for a,b in zip(c['actual'],ex))<=3
 print('PASS 192 archived actual RGB from48 screenshots raw hash, independent exact Fraction compositing weight expansion; max channel delta',mx)

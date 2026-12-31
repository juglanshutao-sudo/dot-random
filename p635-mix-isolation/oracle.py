import pathlib,json,gzip,base64,hashlib,math,statistics
from fractions import Fraction as F
p=pathlib.Path(__file__).parent/'evidence';z=json.loads((p/'pixels.json').read_text());blob=gzip.decompress((p/'raw.json.gz').read_bytes());assert hashlib.sha256(blob).hexdigest()==(p/'raw.sha256').read_text().strip();raw=[base64.b64decode(x) for x in json.loads(blob)];assert len(raw)==72 and len(z['cases'])==576
pairs=[[[50,105,170],[210,170,58]],[[230,195,180],[48,125,90]]];errs=[];groups={}
for c in z['cases']:
 w,h=c['size'];x,y=c['pixel'];bits=raw[c['rawIndex']];assert len(bits)==w*h*3 and hashlib.sha256(bits).hexdigest()==c['sha'];i=3*(y*w+x);pix=list(bits[i:i+3]);assert pix==c['actual']
 a=c['input'];b=pairs[a['p']][int(a['inside'])];alpha=F(str(a['a']));m='normal' if c['iso'] and not a['inside'] else a['m'];expected=[]
 for s,t in zip(a['s'],b):
  v=F(s) if m=='normal' else F(s*t,255) if m=='multiply' else F(s+t)-F(s*t,255)
  expected.append(math.floor(alpha*v+(1-alpha)*t+F(1,2)))
 e=max(abs(q-v) for q,v in zip(pix,expected));assert e<=3;errs.append(e);groups.setdefault((c['viewport'],a['p'],a['a'],a['m'],a['inside'],tuple(a['s'])),{})[c['iso']]=pix
inside=[];outside=[]
for k,v in groups.items(): (inside if k[4] else outside).append(max(abs(a-b) for a,b in zip(v[True],v[False])))
assert max(inside)==0
print(z['browser'],'576 sampled RGB, max prediction error',max(errs),'mean',statistics.mean(errs),'isolation outside max',max(outside),'mean',statistics.mean(outside),'inside max',max(inside),'PASS')

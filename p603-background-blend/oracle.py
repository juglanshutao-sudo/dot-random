import pathlib,json,gzip,base64,hashlib,statistics,math
from fractions import Fraction as F
p=pathlib.Path(__file__).parent/'evidence';z=json.loads((p/'pixels.json').read_text());blob=gzip.decompress((p/'raw.json.gz').read_bytes());assert hashlib.sha256(blob).hexdigest()==(p/'raw.sha256').read_text().strip();raw=[base64.b64decode(x) for x in json.loads(blob)];assert len(raw)==54 and len(z['cases'])==432
backs=[[255,255,255],[42,85,155],[223,170,72]];errs={};groups={}
for c in z['cases']:
 w,h=c['size'];x,y=c['pixel'];a=raw[c['rawIndex']];assert len(a)==w*h*3 and hashlib.sha256(a).hexdigest()==c['sha'];i=(y*w+x)*3;rgb=list(a[i:i+3]);assert rgb==c['actual']
 r=c['input'];b=backs[r['b']];alpha=F(str(r['a']));e=[]
 for u,v in zip(r['s'],b):
  q=F(u) if c['mode']=='normal' else F(u*v,255) if c['mode']=='multiply' else F(u+v)-F(u*v,255)
  e.append(math.floor(alpha*q+(1-alpha)*v+F(1,2)))
 er=max(abs(a-b) for a,b in zip(rgb,e));assert er<=3;errs.setdefault(c['mode'],[]).append(er);groups.setdefault((c['viewport'],r['b'],r['a'],tuple(r['s'])),{})[c['mode']]=rgb
diff=[max(abs(a-b) for a,b in zip(v['multiply'],v['screen'])) for v in groups.values()]
print(z['browser'],'432 sampled RGB, maxima',{k:max(v) for k,v in errs.items()},'mean max-channel errs',{k:statistics.mean(v) for k,v in errs.items()},'screen-multiply max',max(diff),'mean',statistics.mean(diff),'PASS')

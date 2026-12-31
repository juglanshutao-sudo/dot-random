import pathlib,json,gzip,base64,hashlib,statistics,math
from fractions import Fraction as F
p=pathlib.Path(__file__).parent/'evidence';z=json.loads((p/'pixels.json').read_text());blob=gzip.decompress((p/'raw.json.gz').read_bytes());assert hashlib.sha256(blob).hexdigest()==(p/'raw.sha256').read_text().strip();raw=[base64.b64decode(x) for x in json.loads(blob)];assert len(raw)==48 and len(z['cases'])==192
pal=[[[245,45,45],[40,90,230],[255,255,255]],[[40,195,205],[240,145,30],[30,40,65]],[[255,255,255],[0,0,0],[190,140,215]]];errors=[];groups={}
for c in z['cases']:
 w,h=c['size'];x,y=c['pixel'];b=raw[c['rawIndex']];assert len(b)==w*h*3 and hashlib.sha256(b).hexdigest()==c['sha'];i=(y*w+x)*3;actual=list(b[i:i+3]);assert actual==c['actual']
 a=c['input'];A,B,C=pal[a['p']];alpha=F(str(a['a']));over=lambda s,t: [alpha*x+(1-alpha)*y for x,y in zip(s,t)];zone=a['z'];m=c['mode'];v=C if zone=='background' else over(A,C) if zone=='A' else over(B,C) if zone=='B' or m=='group' else over(B,over(A,C));e=[math.floor(x+F(1,2)) for x in v];err=max(abs(q-r) for q,r in zip(actual,e));assert err<=3;errors.append(err);groups.setdefault((c['viewport'],a['p'],a['a'],zone),{})[m]=actual
single=[];overlap=[]
for k,v in groups.items():
 diff=max(abs(a-b) for a,b in zip(v['group'],v['child']));(overlap if k[-1]=='overlap' else single).append(diff)
print(z['browser'],'192 native samples max error',max(errors),'mean',statistics.mean(errors),'nonoverlap max diff',max(single),'overlap max',max(overlap),'mean',statistics.mean(overlap),'PASS')

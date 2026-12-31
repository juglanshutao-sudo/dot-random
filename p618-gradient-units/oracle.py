import pathlib,json,gzip,base64,hashlib,math,statistics
from fractions import Fraction as F
p=pathlib.Path(__file__).parent/'evidence';z=json.loads((p/'pixels.json').read_text());blob=gzip.decompress((p/'raw.json.gz').read_bytes());assert hashlib.sha256(blob).hexdigest()==(p/'raw.sha256').read_text().strip();raw=[base64.b64decode(x) for x in json.loads(blob)];assert len(raw)==32 and len(z['cases'])==192
pal=[[[20,40,200],[220,170,30]],[[235,20,110],[30,170,140]]];err=[];groups={}
for c in z['cases']:
 w,h=c['size'];x,y=c['pixel'];b=raw[c['rawIndex']];assert len(b)==w*h*3 and hashlib.sha256(b).hexdigest()==c['sha'];i=3*(y*w+x);actual=list(b[i:i+3]);assert actual==c['actual'];r=c['r'];box=c['box'];u=F(2*x+1,2)
 t=(u-box['x'])/box['w'] if r['mode']=='objectBoundingBox' else (u-20)/180;t=min(F(1),max(F(0),t));expected=[math.floor(a+(b-a)*t+F(1,2)) for a,b in zip(*pal[r['p']])];e=max(abs(a-b) for a,b in zip(actual,expected));err.append(e);assert e<=3
 key=(c['viewport'],r['w'],r['left'],r['p'],box['id'],tuple(c['pixel']));groups.setdefault(key,{})[r['mode']]=actual
diff=[max(abs(a-b) for a,b in zip(v['objectBoundingBox'],v['userSpaceOnUse'])) for v in groups.values()]
print(z['browser'],'192 native sampled RGB, max prediction error',max(err),'mean',statistics.mean(err),'unit-mode pixel differences max',max(diff),'mean',statistics.mean(diff),'PASS')

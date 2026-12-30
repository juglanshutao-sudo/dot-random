import pathlib,json,gzip,base64,hashlib,statistics,math
p=pathlib.Path(__file__).parent/'evidence';z=json.loads((p/'pixels.json').read_text());blob=gzip.decompress((p/'raw.json.gz').read_bytes());assert hashlib.sha256(blob).hexdigest()==(p/'raw.sha256').read_text().strip();raw=[base64.b64decode(x) for x in json.loads(blob)];assert len(raw)==24 and len(z['cases'])==192
errors=[];dif=[];groups={}
for c in z['cases']:
 w,h=c['size'];x,y=c['pixel'];a=raw[c['rawIndex']];assert hashlib.sha256(a).hexdigest()==c['sha'] and len(a)==w*h*3;i=3*(y*w+x);rgb=list(a[i:i+3]);assert rgb==c['actual']
 r=c['input'];f,b=([0,0,0],[255,255,255]) if r['p']==0 else ([28,110,166],[238,218,174])
 alpha=r['a'] if c['mode']=='alpha' else r['a']*sum(v*k for v,k in zip(r['color'],[.2125,.7154,.0721]))/255
 expected=[math.floor(v*alpha+t*(1-alpha)+.5) for v,t in zip(f,b)]
 err=max(abs(a-b) for a,b in zip(rgb,expected));errors.append(err);assert err<=3
 key=(c['viewport'],r['a'],r['p'],tuple(r['color']));groups.setdefault(key,{})[c['mode']]=rgb
for g in groups.values():dif.append(max(abs(a-b) for a,b in zip(g['alpha'],g['luminance'])))
print(z['browser'],'192 sampled RGB, max theoretical error',max(errors),'mean',statistics.mean(errors),'alpha vs luminance max channel difference',max(dif),'mean',statistics.mean(dif),'PASS')

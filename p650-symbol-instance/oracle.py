import pathlib,json,gzip,base64,hashlib
p=pathlib.Path(__file__).parent/'evidence';z=json.loads((p/'pixels.json').read_text());blob=gzip.decompress((p/'raw.json.gz').read_bytes());assert hashlib.sha256(blob).hexdigest()==(p/'raw.sha256').read_text().strip();raw=[base64.b64decode(x) for x in json.loads(blob)];assert len(raw)==32 and len(z['cases'])==128
for c in z['cases']:
 w,h=c['size'];x,y=c['pixel'];b=raw[c['rawIndex']];assert len(b)==w*h*3 and hashlib.sha256(b).hexdigest()==c['sha'];ix=3*(y*w+x);pix=list(b[ix:ix+3]);assert pix==c['actual']
 r=c['r'];a=c['row'];W,H=r['w'],r['h'];k=min(W/40,H/20)
 if a['id']=='u2':ex=[20,95,40,20]
 elif r['m']=='none':ex=[20,15,W,H]
 else:ex=[20+(W-k*40)/2,15+(H-k*20)/2,k*40,k*20]
 assert a['actual']==ex
 expected=([36,115,170] if r['p']==0 else [50,155,90]) if c['fraction']==.25 else [225,120,42];assert pix==expected
print(z['browser'],'128 raw inherited/explicit-fill pixels exact; 64 use instance native bboxes exact PASS')

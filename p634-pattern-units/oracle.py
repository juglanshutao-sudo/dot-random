import pathlib,json,gzip,base64,hashlib
p=pathlib.Path(__file__).parent/'evidence';z=json.loads((p/'pixels.json').read_text());blob=gzip.decompress((p/'raw.json.gz').read_bytes());assert hashlib.sha256(blob).hexdigest()==(p/'raw.sha256').read_text().strip();raw=[base64.b64decode(x) for x in json.loads(blob)];assert len(raw)==32 and len(z['cases'])==64
total=dark=0
for c in z['cases']:
 w,h=c['size'];bits=raw[c['rawIndex']];assert len(bits)==w*h*3 and hashlib.sha256(bits).hexdigest()==c['sha'];r=c['r'];b=c['box'];x0,y0,bw,bh=map(b.get,['x','y','w','h']);ox,oy=(x0,y0) if r['u']=='objectBoundingBox' else (0,0);px,py=(bw//4,bh//2) if r['u']=='objectBoundingBox' else (20,20);mw,mh=(bw*3//40,bh//4) if r['c']=='objectBoundingBox' else (6,10);mismatch=0;count=0
 for y in range(y0+1,y0+bh-1):
  for x in range(x0+1,x0+bw-1):
   actual=bits[(y*w+x)*3]<100;expected=(x-ox)%px<mw and (y-oy)%py<mh;count+=1;dark+=actual;mismatch+=actual!=expected
 assert mismatch==c['mismatch']==0 and count==c['count'];total+=count
print(z['browser'],'64 native rectangle patterns, all',total,'interior pixels exactly classified;',dark,'motif pixels PASS')

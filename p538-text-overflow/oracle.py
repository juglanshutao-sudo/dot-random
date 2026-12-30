import pathlib,json,gzip,hashlib,base64
p=pathlib.Path(__file__).parent/'evidence';z=json.loads((p/'geometry.json').read_text());blob=gzip.decompress((p/'raster.json.gz').read_bytes());assert hashlib.sha256(blob).hexdigest()==(p/'raster.sha256').read_text().strip();pixels=json.loads(blob);assert len(z['cases'])==len(pixels)==24
counts={k:0 for k in ['overflow','fit']}
for c,pair in zip(z['cases'],pixels):
 a,b=[base64.b64decode(x) for x in pair];w,h=c['pixelSize'];assert len(a)==len(b)==w*h*3 and [hashlib.sha256(x).hexdigest() for x in (a,b)]==c['hashes'];pts=[(i//3%w,i//3//w) for i in range(0,len(a),3) if a[i:i+3]!=b[i:i+3]]
 assert len(pts)==c['pixelDiffCount']
 box=[min(x for x,y in pts),min(y for x,y in pts),max(x for x,y in pts)+1,max(y for x,y in pts)+1] if pts else None;assert box==c['diffBox']
 x,y=c['native'];assert x['client']==y['client']==c['requestedWidth'] and x['scroll']==y['scroll'] and abs(x['range']-y['range'])<.01 and x['direction']==y['direction']==c['dir']
 o=x['scroll']>x['client'];assert bool(pts)==o;counts['overflow' if o else 'fit']+=1
print(z['browser'],counts,'native same-position raster comparison recomputed from all compressed raw RGB bytes PASS')

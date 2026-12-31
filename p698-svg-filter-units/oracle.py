import json,gzip,hashlib,pathlib
r=pathlib.Path(__file__).parent/'evidence';raw=gzip.decompress((r/'raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(r/'raw.sha256').read_text().strip();j=json.loads(raw);checked=0
for c in j['cases']:
 a=c['actual'];w=a['w'];h=w//2;z=a['attrs'];dx=z['dx']*(w if a['pu']=='bbox' else 1);left=20+dx;top=20;right=left+w;bottom=top+h
 if a['fu']=='bbox':x=20+z['x']*w;y=20+z['y']*h;fw=z['ww']*w;fh=z['hh']*h
 else:x,y,fw,fh=z['x'],z['y'],z['ww'],z['hh']
 for i,v in enumerate(c['mask']):
  px=i%200+.5;py=i//200+.5;pred=left<=px<right and top<=py<bottom and x<=px<x+fw and y<=py<y+fh;assert (v=='1')==pred,(a,i);checked+=1
print(j['browser'],len(j['cases']),'captures;',checked,'threshold pixels independent region intersection PASS')

import pathlib,sys,json,gzip,hashlib,math,re,base64,io,unicodedata
from fontTools.ttLib import TTFont
p=pathlib.Path(sys.argv[1]);n=int(p.name[1:4]);raw=gzip.decompress((p/'evidence/raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/raw.sha256').read_text().split()[0];arch=json.loads(raw)
def transfer(a,r):
 c=r/255;v=[float(x) for x in a['table'].split()]
 if a['type']=='table':
  i=min(len(v)-2,int(c*(len(v)-1)));f=c*(len(v)-1)-i;return 255*((1-f)*v[i]+f*v[i+1])
 if a['type']=='discrete':return 255*v[min(len(v)-1,int(c*len(v)))]
 return 255*max(0,min(1,float(a['slope'])*c+float(a['intercept'])))
def pat(kind,s):
 letter=lambda c:unicodedata.category(c).startswith('L')
 if kind=='greek':return all(letter(c) and unicodedata.name(c,'').startswith('GREEK') for c in s)
 if kind=='nonascii':return all(letter(c) and ord(c)>127 for c in s)
 if kind=='consonant':return all(c in 'bcdfghjklmnpqrstvwxyz' for c in s)
 return True
if n==827:
 s=(p/'index.html').read_text();m=re.search(r'data:[^;,]+;base64,([A-Za-z0-9+/=]+)',s);font=base64.b64decode(m.group(1));f=TTFont(io.BytesIO(font));gsub=f['GSUB'].table;cmap=f.getBestCmap();maps={}
 for tag in ['subs','sups']:
  mp={}
  for row in gsub.FeatureList.FeatureRecord:
   if row.FeatureTag==tag:
    for i in row.Feature.LookupListIndex:
     for sub in gsub.LookupList.Lookup[i].SubTable:
      if hasattr(sub,'mapping'):mp.update(sub.mapping)
  maps[tag]=mp
for row in arch['cases']:
 a=row['actual']
 if n==825:
  assert a['scrollTop']==(max(0,min(a['scrollHeight']-a['clientHeight'],a['requested'])) if a['overflow']=='hidden' else 0)
  assert a['floatboxHeight']==(50 if a['overflow']=='hidden' or a['display']=='flow-root' else 12)
 elif n==826:
  for src,out in zip(row['source'],row['output']):
   assert abs(out[0]-transfer(a,src[0]))<=2.1 and out[1:]==src[1:]
 elif n==827:
  assert hashlib.sha256(font).hexdigest()==row['font']['hash'];glyphs=[cmap[ord(c)] for c in a['text']]
  if a['variant']!='normal':glyphs=[maps['subs' if a['variant']=='sub' else 'sups'][g] for g in glyphs]
  assert row['expectedGlyphs']==glyphs
  width=sum(f['hmtx'][g][0] for g in glyphs)*float(a['size'][:-2])/f['head'].unitsPerEm
  assert abs(a['width']-width)<3
 elif n==828:
  value=a['value'];valid=pat(row['kind'],value) if value else not a['required'];assert a['valid']==valid and a['mismatch']==(bool(value) and not pat(row['kind'],value))
print('archive',len(arch['cases']),'verified')

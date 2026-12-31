import io,re,pathlib,sys,hashlib,base64,json,gzip
from fontTools.ttLib import TTFont
p=pathlib.Path(sys.argv[1])
s=(p/'index.html').read_text();m=re.search(r'data:font/woff;base64,([A-Za-z0-9+/=]+)',s)
if not m:m=re.search(r'data:[^;,]+;base64,([A-Za-z0-9+/=]+)',s)
b=base64.b64decode(m.group(1));f=TTFont(io.BytesIO(b));assert f['OS/2'].usWeightClass==400 and f['post'].italicAngle==0
assert not ('fvar' in f)
a=json.loads(gzip.decompress((p/'evidence/raw.json.gz').read_bytes()))
assert all(row['font']['sha256']==hashlib.sha256(b).hexdigest() for row in a['cases'])
for row in a['cases']:
 pix=bytes.fromhex(row['gray_hex']);assert hashlib.sha256(pix).hexdigest()==row['pixelHash'];assert sum(x<128 for x in pix)==row['darkArea']
print('embedded WOFF SHA',hashlib.sha256(b).hexdigest(),'regular nonvariable single face; all recorded raster hashes and dark counts verified')

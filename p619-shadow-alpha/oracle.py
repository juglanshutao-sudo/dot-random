import pathlib,json,gzip,base64,hashlib,statistics
p=pathlib.Path(__file__).parent/'evidence';z=json.loads((p/'pixels.json').read_text());blob=gzip.decompress((p/'raw.json.gz').read_bytes());assert hashlib.sha256(blob).hexdigest()==(p/'raw.sha256').read_text().strip();raw=[base64.b64decode(x) for x in json.loads(blob)];assert len(raw)==len(z['cases'])==48
ratios=[];growth=[]
for c in z['cases']:
 w,h=c['size'];bits=raw[c['rawIndex']];assert len(bits)==w*h*3 and hashlib.sha256(bits).hexdigest()==c['sha'];pts=[];dark=0
 for y in range(h):
  for x in range(90,w):
   i=(y*w+x)*3;pix=bits[i:i+3];assert max(pix)-min(pix)<=1
   m=255-pix[0];dark+=m
   if m>=5:pts.append((x,y))
 bbox=[min(x for x,y in pts),min(y for x,y in pts),max(x for x,y in pts)+1,max(y for x,y in pts)+1];assert dark==c['dark'] and len(pts)==c['count'] and bbox==c['bbox']
 s=c['s'];mode=c['mode'];exp=4800 if mode=='box' or s=='solid' else 1408 if s=='bars' else 2304;x0=8+c['dx'];y0=20
 if c['blur']==0:
  loc=[0,0,80,60] if mode=='box' or s=='solid' else [8,8,72,52] if s=='bars' else [8,6,72,54]
  assert bbox==[x0+loc[0],y0+loc[1],x0+loc[2],y0+loc[3]] and len(pts)==exp and dark==exp*255
 else:
  ratio=dark/(exp*255);assert .88<ratio<1.1 and len(pts)>exp;ratios.append(ratio);growth.append(len(pts)-exp)
print(z['browser'],'48 raw captures, 24 zero-blur exact areas and bboxes, blurred dark-mass ratios',min(ratios),max(ratios),'area growth',min(growth),max(growth),'PASS')

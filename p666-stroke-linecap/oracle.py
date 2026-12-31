import pathlib,json,gzip,base64,hashlib,math
p=pathlib.Path(__file__).parent/'evidence';z=json.loads((p/'pixels.json').read_text());blob=gzip.decompress((p/'raw.json.gz').read_bytes());assert hashlib.sha256(blob).hexdigest()==(p/'raw.sha256').read_text().strip();raw=[base64.b64decode(x) for x in json.loads(blob)];assert len(raw)==len(z['cases'])==54
err={c:[] for c in ['butt','round','square']};zero={}
for c in z['cases']:
 iw,ih=c['size'];bits=raw[c['rawIndex']];assert len(bits)==iw*ih*3 and hashlib.sha256(bits).hexdigest()==c['sha'];pts=[];dark=0
 for i in range(0,len(bits),3):
  v=bits[i];assert max(bits[i:i+3])-min(bits[i:i+3])<=1;dark+=255-v
  if v<128:pts.append((i//3%iw,i//3//iw))
 bbox=[min(x for x,y in pts),min(y for x,y in pts),max(x for x,y in pts)+1,max(y for x,y in pts)+1] if pts else None;area=dark/255;a=c['actual'];assert bbox==a['bbox'] and area==a['area'] and len(pts)==a['thresholdPixels']
 L,w,cap=c['L'],c['w'],c['cap'];r=w/2;extra=0 if cap=='butt' else r;expect=None if L==0 and cap=='butt' else [60-extra,30-r,60+L+extra,30+r];A=L*w+(0 if cap=='butt' else w*w if cap=='square' else math.pi*r*r);assert bbox==expect
 e=abs(area-A);err[cap].append(e);assert e< (1e-8 if cap!='round' else max(4,A*.02))
 if L==0:zero.setdefault(cap,[]).append(area)
print(z['browser'],'54 native caps exact threshold bboxes; max area errors',{k:max(v) for k,v in err.items()},'zero length areas',{k:(min(v),max(v)) for k,v in zero.items()},'PASS')

from pathlib import Path
import subprocess,json,math,colorsys,hashlib
r=Path(__file__).resolve().parents[4];p=r/'p27-contrast-lab'
data=json.loads(subprocess.check_output(['node','-e','console.log(JSON.stringify(require("./model.cjs").experiment(42,160)))'],cwd=p))
def rgb(s):return tuple(int(s[i:i+2],16) for i in (1,3,5))
def contrast(a,b):
  def lum(c):
    def lin(x):
      x=x/255
      return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
    return sum(w*lin(v) for w,v in zip((.2126,.7152,.0722),c))
  hi,lo=sorted([lum(a),lum(b)],reverse=True)
  return (hi+.05)/(lo+.05)
def distance2(a,b):return sum((x-y)**2 for x,y in zip(a,b))
def quant(x):return tuple(max(0,min(255,math.floor(v*255+.5))) for v in x)
def candidates(f,kind):
  yield f
  if kind=='hsl':
    h,_,s=colorsys.rgb_to_hls(*(x/255 for x in f))
    for k in range(256):yield quant(colorsys.hls_to_rgb(h,k/255,s))
  else:
    for k in range(256):
      for end in (0,255):yield tuple(math.floor(v+(end-v)*k/255+.5) for v in f)
mismatch=[];counts={'hsl':0,'blend':0};wins={'hsl':0,'blend':0,'tie':0};impossible=already=0
for row in data['rows']:
 f=rgb(row['fore']);b=rgb(row['back']);target=row['target'];orig=contrast(f,b);assert abs(orig-row['original'])<1e-12
 if orig>=target:already+=1
 else:
  if max(contrast((0,0,0),b),contrast((255,255,255),b))<target:impossible+=1
 for kind in ['hsl','blend']:
  good=[(distance2(c,f),-contrast(c,b),c) for c in candidates(f,kind) if contrast(c,b)>=target]
  best=min(good) if good else None;j=row[kind]
  assert (j is None)==(best is None)
  if j:
   assert contrast(rgb(j['hex']),b)>=target;assert abs(contrast(rgb(j['hex']),b)-j['ratio'])<1e-12
   assert abs(math.sqrt(distance2(rgb(j['hex']),f))-j['distance'])<1e-10;counts[kind]+=1
   if distance2(rgb(j['hex']),f)!=best[0]: mismatch.append((row['i'],kind,distance2(rgb(j['hex']),f),best[0],j['hex'],best[-1]))
 if row['hsl'] and row['blend'] and orig<target:
  a=distance2(rgb(row['hsl']['hex']),f);b0=distance2(rgb(row['blend']['hex']),f);wins['hsl' if a<b0 else 'blend' if b0<a else 'tie']+=1
assert counts=={'hsl':144,'blend':144} and wins=={'hsl':27,'blend':69,'tie':32} and already==16 and impossible==16
print(json.dumps({'index_sha256':hashlib.sha256((p/'index.html').read_bytes()).hexdigest(),'model_sha256':hashlib.sha256((p/'model.cjs').read_bytes()).hexdigest(),'cases':len(data['rows']),'minimum_candidate_distances_independently_verified':sum(counts.values())-len(mismatch),'rounding_mismatches':mismatch,'counts':counts,'wins':wins,'already':already,'provablyImpossibleByEndpoints':impossible},indent=2))

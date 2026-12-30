from pathlib import Path
import json,math,collections,gzip,hashlib
P=Path('evidence/pixels.json');raw=P.read_bytes() if P.exists() else gzip.decompress(Path(str(P)+'.gz').read_bytes());D=json.loads(raw)['cases'];assert len(D)==98
if Path('evidence/pixels.sha256').exists():assert hashlib.sha256(raw).hexdigest()==Path('evidence/pixels.sha256').read_text().split()[0]
counts=collections.Counter()
def op(v,k,b,c):return v*b if k=='B'else 127.5+(v-127.5)*c
def clamp(x):return min(255,max(0,x))
def model(rgb,b,c,m,stage):return [math.floor(clamp(op(clamp(op(v,m[0],b,c))if stage else op(v,m[0],b,c),m[1],b,c))+.5)for v in rgb]
for z in D:
 b,c=z['b']/100,z['c']/100;rows=z['rows'];assert len(rows)==16 and len(z['pixels'])==48
 for q in rows:
  for m in ['BC','CB']:
   for label in ['stage','final']:
    expect=model(q['rgb'],b,c,m,label=='stage');assert max(abs(x-y)for x,y in zip(expect,q[m][label]))<=1
 for px in z['pixels']:
  i,m=px['i'],px['mode'];rgb=rows[i]['rgb'];actual=px['pixel']
  if m=='raw':assert actual==rgb;continue
  errs=[max(abs(x-y)for x,y in zip(actual,model(rgb,b,c,m,stage)))for stage in [True,False]]
  assert abs(px['stageError']-errs[0])<=1 and abs(px['finalError']-errs[1])<=1
  assert min(errs)<=2
  counts['stage_gt2']+=errs[0]>2;counts['final_gt2']+=errs[1]>2;counts['filtered']+=1
print('PASS 98 archived native screenshots 4704 color centers, independent affine transfer/rounding and clip-stage versus final comparison; both-model union tolerance 2',dict(counts))

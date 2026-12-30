import pathlib,json,gzip,hashlib,decimal,collections
D=decimal.Decimal
p=pathlib.Path(__file__).parent/'evidence';raw=gzip.decompress((p/'pixels.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'pixels.sha256').read_text().strip();d=json.loads(raw);assert len(d['cases'])==98
def color(rgb,b,c,o,stage):
 ans=[]
 for x in rgb:
  y=D(x)/255
  for i,k in enumerate(o):
   y=y*b if k=='B' else D('.5')+(y-D('.5'))*c
   if stage or i==1:y=max(D(0),min(D(1),y))
  ans.append(int((255*y).quantize(D(1),rounding=decimal.ROUND_HALF_UP)))
 return ans
stats=collections.defaultdict(list);changed=0
for q in d['cases']:
 b,c=D(q['b'])/100,D(q['c'])/100;rows=q['rows'];by={}
 for s in q['pixels']:
  r=rows[s['i']];mode=s['mode'];actual=s['pixel'];by[(s['i'],mode)]=actual
  if mode=='raw':assert actual==r['rgb'];continue
  err=[]
  for which,flag in [('stage',True),('final',False)]:
   expected=color(r['rgb'],b,c,mode,flag);assert max(abs(x-y) for x,y in zip(expected,r[mode][which]))<=1
   e=max(abs(x-y) for x,y in zip(expected,actual));assert abs(e-s[which+'Error'])<=1;stats[which].append(e);err.append(e)
  assert err[0]<=2
 changed+=sum(by[(i,'BC')]!=by[(i,'CB')] for i in range(16))
for k,v in stats.items():print(k,len(v),'max',max(v),'MAE of channel-max',round(sum(v)/len(v),4),'>2',sum(x>2 for x in v))
print('Native order outputs differ for',changed,'of',98*16,'paired swatches')
print('98 screenshot cases, source/control pixels and Decimal two-model predictions independently reconstructed PASS')

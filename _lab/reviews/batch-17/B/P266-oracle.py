import random,json,subprocess,datetime as dt
rng=random.Random(266);abc='0123456789ABCDEFGHJKMNPQRSTVWXYZ';cases=[]
for i in range(140):cases.append((rng.randrange(2**48),rng.randrange(2**80)))
cases += [(0,0),(2**48-1,2**80-1),(2**48-1,0),(1,2**79)]
def enc(v):
 return ''.join(abc[(v>>k)&31] for k in range(125,-1,-5))
def iso(t):
 # Gregorian repeats weekdays/calendar every 400 years (146097 days).
 # map into a Python representable year then restore era.
 days,ms=divmod(t,86400000);era,day=divmod(days,146097)
 d=dt.datetime(1970,1,1)+dt.timedelta(days=day,milliseconds=ms)
 y=d.year+era*400;prefix=f'{y:04d}' if y<10000 else f'+{y:06d}'
 return prefix+d.isoformat(timespec='milliseconds')[4:]+'Z'
input=[[str(t),f'{h:020X}',enc((t<<80)|h)] for t,h in cases]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(([t,h,s])=>[M.encode(t,h),M.decode(s.toLowerCase())])))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(input).encode()))
for (t,h),(s,d) in zip(cases,out):
 v=(t<<80)|h
 assert s==enc(v) and d==dict(id=s,timestamp=str(t),tail=f'{h:020X}',hex=f'{v:032X}',iso=iso(t))
# reference lexical byte ordering
ids=[x[2] for x in input[:100]][::-1]
js="const M=require('./model');console.log(JSON.stringify(M.sort(JSON.parse(require('fs').readFileSync(0,'utf8'))).map(x=>x.id)))"
assert json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(ids).encode()))==sorted(ids)
print('PASS 144 independent 128-bit ULID encoding/decoding and Gregorian extended-year ISO, lexical sort100')

import json,random,struct,math,subprocess
from fractions import Fraction
rng=random.Random(73)
H=['0000000000000000','8000000000000000','0000000000000001','8000000000000001','000fffffffffffff','0010000000000000','7fefffffffffffff','ffefffffffffffff','7ff0000000000000','fff0000000000000','7ff8000000000001','fff0000000000001']+[f'{rng.getrandbits(64):016x}' for _ in range(200)]
D=['0','-0','0.1','-0.1','0.5','9007199254740993','9007199254740995','5e-324','1e-325','-1e-325','1e309','-1e309','1.7976931348623157e308','2.2250738585072014e-308']+[f'{rng.randrange(-10**18,10**18)}e{rng.randrange(-350,310)}' for _ in range(170)]
# exact midpoints including subnormal and adjacent doubles; finite decimal Fraction denominator power-of-two.
def hexfloat(x):return struct.pack('>d',x).hex()
def val(h):return struct.unpack('>d',bytes.fromhex(h))[0]
def dec(f):
 d=f.denominator;n=f.numerator
 k=d.bit_length()-1;assert d==2**k
 return ('-' if n<0 else '')+str(abs(n)*5**k)+'e-'+str(k)
for h in H[:8]+H[12:32]:
 x=val(h);y=math.nextafter(x,math.inf)
 if math.isfinite(x)and math.isfinite(y):D.append(dec((Fraction(x)+Fraction(y))/2))
js="""const M=require('./model');let x=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify([x[0].map(M.decode),x[1].map(M.decimal)]))"""
hs,ds=json.loads(subprocess.run(['node','-e',js],input=json.dumps([H,D]),text=True,capture_output=True,check=True).stdout)
def check(h,z):
 x=val(h)
 kind='nan' if math.isnan(x) else 'infinity' if math.isinf(x) else 'zero' if x==0 else 'subnormal' if abs(x)<2**-1022 else 'normal'
 assert z['hex']==h and z['kind']==kind and z['bits']==f'{int(h,16):064b}'
 if kind!='nan':
  assert z['prev']==(None if x==-math.inf else hexfloat(math.nextafter(x,-math.inf)))
  assert z['next']==(None if x==math.inf else hexfloat(math.nextafter(x,math.inf)))
  if math.isfinite(x):
   f=Fraction(int(z['mantissa']))*Fraction(2)**z['power']*(-1 if z['sign'] else 1)
   assert f==Fraction(x)
for h,z in zip(H,hs):check(h,z)
for d,z in zip(D,ds):
 x=float(d);check(hexfloat(x),z)
 if math.isinf(x):assert z['rounding']=='overflow';continue
 f=Fraction(d);e=Fraction(x)-f
 assert Fraction(z['error'])==e,(d,z,e)
 expected='exact' if not e else 'up' if e>0 else 'down'
 if e:
  other=math.nextafter(x,-math.inf if e>0 else math.inf)
  if math.isfinite(other) and Fraction(other)-f==-e:expected='tie'
 assert z['rounding']==expected,(d,z,expected)
print(len(H),'patterns and',len(D),'decimal/halfway inputs matched Python IEEE64 struct, Fraction, nextafter')

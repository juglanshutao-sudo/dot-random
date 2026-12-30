import json,random,subprocess,decimal,itertools
D=decimal.Decimal
colors=['black','brown','red','orange','yellow','green','blue','violet','gray','white'];M=colors+['gold','silver'];tol={'brown':D('1'),'red':D('2'),'green':D('.5'),'blue':D('.25'),'violet':D('.1'),'gray':D('.05'),'gold':D('5'),'silver':D('10')}
rng=random.Random(21);cases=[]
for n in [2,3]:
 for m,t in itertools.product(M,tol):
  for i in range(4):cases.append([rng.choice(colors[1:])]+rng.choices(colors,k=n-1)+[m,t])
expected=[];bounds=[]
for c in cases:
 sig=int(''.join(str(colors.index(x))for x in c[:-2]));m=c[-2];t=c[-1];e=M.index(m)if m in colors else -1 if m=='gold'else -2
 nominal=D(sig)*D(10)**e;lo=nominal*(1-tol[t]/100);hi=nominal*(1+tol[t]/100);bp=int(tol[t]*100)
 expected.append(dict(colors=c,sig=sig,exponent=e,bp=bp,nominal=str(int(nominal*10**6)),low=str(int(lo*10**6)),high=str(int(hi*10**6))))
 bounds.append([format(v,'f')for v in [lo,hi,lo-D('.000001'),hi+D('.000001')]])
 # Normalize test string excess zeros to fit ≤6 fractional places and allowed nonnegative.
 bounds[-1]=[format(D(v).quantize(D('.000001')),'f')for v in bounds[-1]]
bad=[['black','red','brown','gold'],['red','red','constructor','gold'],['red','red','gold','black'],['red','red','brown','toString'],['red','red','gold'],['red','gold','red','brown']]
js="""const M=require('./model');let [c,b,bad]=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify([c.map((x,i)=>{let r=M.calc(x);return {r,m:b[i].map(v=>M.measured(r,v)),f:[M.fmt(r.nominal),M.fmt(r.low),M.fmt(r.high)]}}),bad.map(x=>{try{M.calc(x);return true}catch{return false}})],(k,v)=>typeof v==='bigint'?String(v):v))"""
o,z=json.loads(subprocess.run(['node','-e',js],input=json.dumps([cases,bounds,bad]),text=True,check=True,capture_output=True).stdout)
for r,e in zip(o,expected):
 assert r['r']==e and r['m']==[True,True,False,False]
 assert [D(s)*10**6 for s in r['f']]==[D(e[k])for k in ['nominal','low','high']]
assert z==[False]*len(bad)
print(len(cases),'4/5-band exact Decimal true nominal and tolerance microohms, every multiplier/tolerance color, inclusive endpoint and 1µΩ outside; six invalid')

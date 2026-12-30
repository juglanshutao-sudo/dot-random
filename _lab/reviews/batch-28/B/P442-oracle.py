import json,subprocess,urllib.parse,re,random
rng=random.Random(442)
reserved=":/?#[]@!$&'()*+,;="
def enc(s,keep):
 if not keep:return urllib.parse.quote(s,safe='')
 return ''.join(part if re.fullmatch(r'%[0-9a-fA-F]{2}',part) else urllib.parse.quote(part,safe=reserved) for part in re.split(r'(%[0-9a-fA-F]{2})',s))
cases=[]
pool=['','abc','a b','a+b','%20','%c3%a9','%bad','/a?b#c','汉😀','a[,]','a!$&\'()','é','你好\r\n🌿','~_-.','%G6','\x00','\t','😀'*250]
for v in pool:
 for op in ['', '+', '#']:
  cases.append(('https://example.invalid/root/'+ '{'+op+'x}',{'x':v}))
cases += [('{x}{+bare}{#nil}{#empty}',{'x':'a','nil':None,'empty':''}),('{__proto__}/{constructor}/{toString}',{'__proto__':'ok','constructor':'good','toString':'fine'})]
for i in range(60):
 v={k:rng.choice(pool+[None]) for k in ('x','a','b','y')}
 tmpl='/%2f'.join('{'+rng.choice(['','+','#'])+rng.choice(['x','a','b','y','missing'])+'}' for _ in range(8))
 cases.append((tmpl,v))
invalid=[('',{}),('xx {x}',{}),('{x',{}),('x}',{}),('{x,y}',{}),('{?x}',{}),('{x:2}',{}),('{x*}',{}),('{a.b}',{}),('%G0',{}),('{x}',{'x':['a']}),('{x}',{'x':123}),('{x}',{'x':'a'*501}),('{x}'*65,{}),('{x}',{'x':'\ud800'}),('{x}'*64,{'x':'😀'*250})]
code="""const M=require('./model.js');const c=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(c.map(([t,v])=>{try{return M.expand(t,v)}catch(e){return {error:e.message}}})));"""
r=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(cases+invalid).encode()))
for (t,v),z in zip(cases,r):
 def expand(m):
  op,k=m.group(1),m.group(2)
  if v.get(k) is None:return ''
  return ('#' if op=='#' else '')+enc(v[k],bool(op))
 expected=re.sub(r'\{([+#]?)([A-Za-z0-9_]+)\}',expand,t)
 assert z.get('result')==expected,(t,v,z,expected)
 assert ''.join(k['output'] for k in z['trace'])==expected
 assert z['expressions']==len(re.findall(r'\{[+#]?[A-Za-z0-9_]+\}',t))
for c,z in zip(invalid,r[len(cases):]):assert 'error' in z,(c,z)
print('PASS',len(cases),'independent urllib Unicode/percent/reserved expansions and complete trace outputs,',len(invalid),'malformed/unsupported/bounds cases')

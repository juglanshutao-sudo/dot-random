import urllib.parse as U,random,json,subprocess,re
rng=random.Random(44)
atoms=['','x','a+b','%2B','%20','%E7%8C%AB','%F0%9F%90%88','%23','%26','%3D','x=y','!','%00','%7F','漢','*','~']
cases=['','&','&&','a','a=','a=1&a=2','a+b=%2B+%20','a=%2B%20','%23=x','x=y=z']
for i in range(170):cases.append('&'.join(rng.choice(atoms)+(('='+rng.choice(atoms))if rng.random()<.8 else '')for _ in range(rng.randrange(0,12))))
def dec(s):return U.unquote(s,encoding='utf8',errors='strict')
def form_enc(s):
 # HTML form serialization leaves alphanumeric and *-._ unchanged, space '+'; tilde percent encoded.
 return U.quote_plus(s,safe='*').replace('~','%7E')
def oracle(s):
 r=[];f=[]
 if s:
  for i,p in enumerate(s.split('&'),1):
   k,sep,v=p.partition('=');record=dict(segment=i,rawKey=k,rawValue=v,hasEquals=bool(sep))
   r.append(dict(**record,key=dec(k),value=dec(v)))
   if p:f.append(dict(**record,key=dec(k.replace('+',' ')),value=dec(v.replace('+',' '))))
 return dict(rfc=r,form=f,rfcEncoded='&'.join(U.quote(x['key'],safe='')+('='+U.quote(x['value'],safe='')if x['hasEquals']else'')for x in r),formEncoded='&'.join(form_enc(x['key'])+'='+form_enc(x['value'])for x in f))
urls=['https://example.test/path?a+b=x%2B#f','http://example.test:80/','https://EXAMPLE.test:443/a/../b?','https://example.test/?a=1&&a=2#','https://example.test/%E7%8C%AB?q=%23','https://example.test:8443/#x%20y']
bad=['%','%G1','%C0%80','%ED%A0%80','x=#','x=\x00','%F4%90%80%80']
badurl=['ftp://example.test/a','https://a@b.test/','https://example.test/a b','https://example.test/%GG','https://example.test:99999/','/relative?a=1','https://example.test\\a']
js="""const M=require('./model');let [q,u,b,bu]=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify([q.map(M.query),u.map(M.inspect),[...b.map(x=>{try{M.query(x);return true}catch{return false}}),...bu.map(x=>{try{M.inspect(x);return true}catch{return false}})]]))"""
o,uu,bb=json.loads(subprocess.run(['node','-e',js],input=json.dumps([cases,urls,bad,badurl]),text=True,check=True,capture_output=True).stdout)
for s,a in zip(cases,o):assert a==oracle(s),(s,a,oracle(s))
for u,a in zip(urls,uu):
 p=U.urlsplit(u);pre,sep,fragment=u.partition('#');has='?'in pre
 assert a['scheme']==p.scheme+':'and a['host']==p.hostname and a['rawQuery']==p.query and a['hasQuery']==has and a['rawFragment']==(fragment if sep else None) and a['query']==oracle(p.query)
assert bb==[False]*(len(bad)+len(badurl))
print(len(cases),'query strings Python percent/plus/empty/duplicate roundtrip, six full URL raw fields, fourteen malformed cases')

import json,random,subprocess,hashlib
r=random.Random(65)
def canonical(v):
 if isinstance(v,dict):return '{'+','.join(canonical(k)+':'+canonical(v[k]) for k in sorted(v,key=lambda k:k.encode('utf-16-be')))+'}'
 if isinstance(v,list):return '['+','.join(map(canonical,v))+']'
 return json.dumps(v,ensure_ascii=False,separators=(',',':'))
keys=['z','a','10','2','1','\u20ac','\U0001f600','\ue000','猫','__proto__','a/b~','\t','"']
def gen(depth):
 v=r.randrange(5 if depth<4 else 3)
 if v==0:return r.choice([None,True,False])
 if v==1:return r.randint(-9007199254740991,9007199254740991)
 if v==2:return ''.join(r.choice(keys) for i in range(r.randrange(12)))
 if v==3:return [gen(depth+1) for i in range(r.randrange(7))]
 return {k:gen(depth+1) for k in r.sample(keys,r.randrange(len(keys)+1))}
Q=[];expect=[]
for i in range(280):
 v=gen(0);Q.append(json.dumps(v,ensure_ascii=i%2==0,indent=1 if i%3==0 else None));expect.append(canonical(v))
Q+=['-0','{"\\u0062":1,"a":"\\/"}','{"𐀀":1,"\ue000":2}'];expect+=['0','{"a":"/","b":1}','{"𐀀":1,"\ue000":2}']
bad=['{"a":1,"\\u0061":2}','{"x":{"x":1,"x":2}}','"\\ud800"','"\\udfff"','"\\uffff"','"\\ufdd0"','1.0','1e0','9007199254740992','-9007199254740992','01','{"a":1,}','[1,]','{}[]','NaN','"\\x20"','['*32+'0'+']'*32]
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>{try{return M.canon(x)}catch(e){return null}})))"],input=json.dumps(Q+bad).encode()))
assert out[:len(Q)]==expect
assert all(v is None for v in out[len(Q):])
print('PASS',len(Q),'independent recursive UTF16-BE sorted canonical outputs, integer/-0, escaped Unicode, and',len(bad),'invalid cases')

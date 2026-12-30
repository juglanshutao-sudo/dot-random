import json,random,subprocess,copy
rng=random.Random(73)
cases=[];expected=[]
keys=['a','/','~','__proto__','constructor','01','']
escape=lambda k:k.replace('~','~0').replace('/','~1')
for i in range(130):
 d={k:rng.randrange(100)for k in keys};d['list']=[rng.randrange(30)for _ in range(5)]
 q=copy.deepcopy(d);ops=[]
 for j in range(20):
  k=rng.choice(keys+['list']);op=rng.choice(['add','replace','test','remove'])
  if k=='list':
   L=q[k]
   if op=='add':
    idx=rng.randrange(len(L)+1);v=rng.randrange(100);path='/list/'+('-'if idx==len(L)and rng.random()<.5 else str(idx));L.insert(idx,v)
   elif not L:continue
   else:
    idx=rng.randrange(len(L));path='/list/'+str(idx)
    if op=='replace':v=rng.randrange(100);L[idx]=v
    elif op=='test':v=L[idx]
    else:L.pop(idx)
  else:
   path='/'+escape(k)
   if op=='add':v=rng.randrange(100);q[k]=v
   elif k not in q:continue
   elif op=='replace':v=rng.randrange(100);q[k]=v
   elif op=='test':v=q[k]
   else:del q[k]
  ops.append(dict(op=op,path=path,**({}if op=='remove'else {'value':v})))
 cases.append([json.dumps(d),json.dumps(ops)]);expected.append(q)
cases.extend([['{"a":1}','[{"op":"replace","path":"","value":null}]'],['{"a":1}','[{"op":"test","path":"","value":{"a":1}}]']]);expected.extend([None,{'a':1}])
bad=[['{"a":1,"\\u0061":2}','[]'],['{"a":9007199254740992}','[]'],['{}','[{"op":"add","path":"/~2","value":1}]'],['{"a":1}','[{"op":"replace","path":"/b","value":2}]'],['[1]','[{"op":"add","path":"/01","value":2}]'],['[1]','[{"op":"remove","path":"/-"}]'],['{"a":1}','[{"op":"replace","path":"/a","value":2},{"op":"test","path":"/a","value":1}]'],['{"a":1}','[{"op":"remove","path":""}]']]
js="""const M=require('./model');const d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(([s,p])=>{try{let input=M.parse(s),v=M.apply(input,M.parse(p));return{ok:true,v,input}}catch(e){return{ok:false}}})))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases+bad),text=True,check=True,capture_output=True).stdout)
for r,e,(s,p) in zip(o,expected,cases):
 assert r==dict(ok=True,v=e,input=json.loads(s)),(s,p,r,e)
assert all(not r['ok']for r in o[len(cases):])
print(len(cases),'random RFC subset patches, slash/tilde/empty/prototype-key data and array mutations exact; original input unchanged;',len(bad),'invalid/transaction failed cases rejected')

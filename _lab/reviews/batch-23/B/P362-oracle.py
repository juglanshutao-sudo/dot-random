import json,random,subprocess
from jsonschema import Draft202012Validator
r=random.Random(92);values=[None,True,False,0,1,1.5,'','a',[],[1,True],{}, {'x':1},{'a/b~':None},{'__proto__':1}, {'x':0,'y':[]} ]
S=[True,False,{},*({'type':t} for t in ['null','boolean','object','array','number','integer','string']),{'type':['number','null']},{'enum':[True,1,{'a':[False,1]}]},{'properties':{'a/b~':{'type':'string'},'x':{'type':['null','integer']},'__proto__':False},'required':['a/b~'],'additionalProperties':False},{'items':{'type':'integer'}},{'items':False},{'properties':{'x':{'items':{'type':'boolean'}}}}]
Q=[(s,v) for s in S for v in values]
for i in range(400):
 key=r.choice(['x','a/b~','__proto__','constructor','y']);typ=r.choice(['string','number','integer','boolean','null','array','object'])
 s={'properties':{key:{'type':typ}},'additionalProperties':r.choice([True,False]),'required':r.choice([[],[key]])}
 v=r.choice(values) if i%3 else {key:r.choice(values)}
 Q.append((s,v))
R=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(([s,x])=>M.run(JSON.stringify(s),JSON.stringify(x)))))"],input=json.dumps(Q).encode()))
def ptr(parts):return ''.join('/'+str(x).replace('~','~0').replace('/','~1') for x in parts)
for (s,v),z in zip(Q,R):
 val=Draft202012Validator(s);assert val.is_valid(v)==z['valid'],(s,v,z)
 for e in z['errors']:
  assert e['path']=='' or e['path'].startswith('/')
  if e['keyword'] not in ['additionalProperties','required','false schema']:
   errors=list(val.iter_errors(v));assert any(ptr(x.path)==e['path'] and x.validator==e['keyword'] for x in errors)
print('PASS',len(Q),'independent jsonschema Draft202012 bounded subset incl enum bool/number distinction, escaped keys, prototypes, errors')

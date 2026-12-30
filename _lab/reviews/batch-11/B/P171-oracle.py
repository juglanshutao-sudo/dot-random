import json,random,subprocess,tomllib,configparser
rng=random.Random(41);cases=[];expected=[]
# Valid restricted TOML with independent tomllib flatten; explicit separate sections/dotted subkeys.
for i in range(90):
 lines=['root = true','num = -42','a.x = 1','a.y = "x#y"']
 for j in range(rng.randrange(1,9)):
  t=f's{j}';lines+=['['+t+']',f'value = {rng.randrange(-1000,1001)}','sub.k = false','sub.name = \'x#y\'']
 s='\n'.join(lines);d=tomllib.loads(s)
 def flat(a,p=()):
  out=set()
  for k,v in a.items():
   q=p+(k,);out.add((q,'table'if isinstance(v,dict)else'value'))
   if isinstance(v,dict):out|=flat(v,q)
  return out
 cases.append([s,'toml']);expected.append(flat(d))
# valid explicit nested tables then supertable (implicit table promoted).
s='[a.b]\nx=1\n[a]\ny=2\n[a.c]\nz=true';cases.append([s,'toml']);expected.append(flat(tomllib.loads(s)))
bad=['a=1\na=2','a=1\na.b=2','a.b=1\n[a]\nx=2','[a]\nx=1\n[a]\ny=2','[a]\n[a.b]\nx=1\n[a.b]\ny=2','a.b=1\na=2','[a.b]\nx=1\n[a]\nb.c=2']
for s in bad:
 try:tomllib.loads(s);raise AssertionError(('unexpected TOML accepted',s))
 except tomllib.TOMLDecodeError:pass
# INI test via independent configparser with case-sensitive key and section names, no inline comment.
I='[App]\nA=1\na=2\nalpha.beta=x\n[app]\nA=3';C=configparser.ConfigParser(interpolation=None);C.optionxform=str;C.read_string(I);iexp={(tuple([s,k]),'value')for s in C.sections()for k in C[s]}|{((s,),'section')for s in C.sections()}
js="""const M=require('./model');let [c,b,i]=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify([c.map(([s,m])=>M.audit(s,m)),b.map(s=>M.audit(s,'toml')),M.audit(i,'ini'),M.audit('[x]\\na=1\\n[x]\\na=2','ini'),M.audit('a=[]\\n[[b]]\\nc=1','toml')]))"""
o,z,ini,du,unsupported=json.loads(subprocess.run(['node','-e',js],input=json.dumps([cases,bad,I]),text=True,check=True,capture_output=True).stdout)
for r,e in zip(o,expected):
 assert not r['issues'] and {(tuple(x['path']),'table'if x['kind'].startswith('table-')else x['kind'])for x in r['entries']}==e,(r,e)
for r in z:assert any(x['code']in ['duplicate-key','duplicate-table','collision']for x in r['issues'])
assert not ini['issues'] and {(tuple(x['path']),x['kind'])for x in ini['entries']}==iexp
assert [x['code']for x in du['issues']]==['duplicate-section','duplicate-key']
assert [x['code']for x in unsupported['issues']]==['unsupported','unsupported','scope']
print(len(cases),'TOML accepted documents independent tomllib table/key flatten; seven genuine TOML invalid collisions, INI case sensitivity/duplicate and unsupported-scope behavior')

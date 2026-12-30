import random,json,subprocess
rng=random.Random(18);cases=[]
ident=['0','1','2','19','99999999999999999999999999999999999','a','A','alpha','beta','rc','-','x-y','00a','1a']
for i in range(90):
 versions=[]
 for j in range(rng.randrange(1,80)):
  v='.'.join(str(rng.choice([0,1,2,3,10,10**50+5]))for _ in range(3))
  if rng.random()<.7:v+='-'+'.'.join(rng.choices(ident,k=rng.randrange(1,6)))
  if rng.random()<.7:v+='+'+'.'.join(rng.choices(ident+['00'],k=rng.randrange(1,5)))
  versions.append(v)
  if rng.random()<.1:versions.append(v.split('+')[0]+'+other')
 cases.append('\r\n'.join(versions))
cases.append('\n'.join(['1.0.0-alpha','1.0.0-alpha.1','1.0.0-alpha.beta','1.0.0-beta','1.0.0-beta.2','1.0.0-beta.11','1.0.0-rc.1','1.0.0','1.0.0+001']))
def key(s):
 a=s.split('+')[0];core,sep,pre=a.partition('-');p=pre.split('.')if sep else []
 return tuple(map(int,core.split('.')))+(1 if not p else 0,tuple((0,int(x))if x.isdigit()else(1,x)for x in p))
bad=['v1.0.0','01.1.0','1.01.0','1.0.01','1.0','1.0.0-01','1.0.0-alpha..beta','1.0.0+','1.0.0-','1.0.0-α','1.0.0+foo_bar','1.0.0-01.0']
js="""const M=require('./model');let [d,b]=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify([d.map(M.sort),b.map(x=>{try{M.parse(x);return true}catch{return false}})]))"""
o,z=json.loads(subprocess.run(['node','-e',js],input=json.dumps([cases,bad]),text=True,check=True,capture_output=True).stdout)
for s,a in zip(cases,o):
 vs=s.splitlines();p=sorted(enumerate(vs,1),key=lambda x:key(x[1]));rank=0;last=None
 for r,(i,v)in zip(a,p):
  k=key(v);rank+=last!=k;last=k
  corepre,sep,build=v.partition('+');core,sep2,pre=corepre.partition('-')
  assert r==dict(raw=v,line=i,rank=rank,core=core.split('.'),pre=pre.split('.')if sep2 else[],build=build.split('.')if sep else[])
assert z==[False]*len(bad)
print(len(cases),'version lists independent Python unbounded integer tuple precedence, stable build ties/ranks, 12 invalid strings')

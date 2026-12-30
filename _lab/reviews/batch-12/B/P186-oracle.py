import random,json,subprocess,decimal,math
from decimal import Decimal as D
rng=random.Random(34);cases=[];expected=[]
for i in range(320):
 mode=rng.choice(['font','width']);u=rng.choice(['px','em','rem','%']);c={k:str(D(rng.randrange(1,100000))/100)for k in ['root','parent','element','container']};v=str(D(rng.randrange(0,100000))/100)
 root,parent,element,container=[D(c[k])for k in ['root','parent','element','container']]
 em=parent if mode=='font'else element;pct=parent if mode=='font'else container
 px=D(v)*{'px':1,'rem':root,'em':em,'%':pct/100}[u]
 cases.append([v,u,mode,c]);expected.append(dict(px=px,rem=px/root,em=px/em,percent=px/pct*100,emBase=em,pctBase=pct))
bad=[['','px','font',dict(root='1',parent='1',element='1',container='1')],['-1','px','font',dict(root='1',parent='1',element='1',container='1')],['1e3','px','font',dict(root='1',parent='1',element='1',container='1')],['1','vh','font',dict(root='1',parent='1',element='1',container='1')],['1','px','width',dict(root='0',parent='1',element='1',container='1')]]
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(x=>{try{return M.convert(...x)}catch{return null}})))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases+bad),text=True,check=True,capture_output=True).stdout)
err=0
for r,e in zip(o,expected):
 for k,v in e.items():
  d=abs(r[k]-float(v))/max(1,abs(float(v)));err=max(d,err);assert d<1e-12,(r,e)
assert o[len(expected):]==[None]*len(bad)
print(len(cases),'independent Decimal context conversion, four units both contexts and five invalid, max normalized difference',err)

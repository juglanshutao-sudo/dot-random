import random,json,subprocess
rng=random.Random(13)
cases=[];expected=[]
def make(depth=0):
 if depth>3 or rng.random()<.2:return rng.choice(['x',' y ',r'\alpha',r'\%',r'\{',r'% ignore \left( }'+ '\n']),[0,0,0,0,0]
 choices=['brace','environment','sized','math','literal','concat']
 kind=rng.choice(choices)
 a,n=make(depth+1);b,m=make(depth+1)
 counts=[x+y for x,y in zip(n,m)]
 if kind=='brace':text='{'+a+b+'}';counts[0]+=1
 elif kind=='environment':text=r'\begin{foo}'+a+b+r'\end{foo}';counts[1]+=1
 elif kind=='sized':text=r'\left['+a+b+r'\right)';counts[2]+=1
 elif kind=='math':text=r'\('+a+b+r'\)';counts[3]+=1
 elif kind=='literal':text='('+a+b+')';counts[4]+=1
 else:text=a+b
 return text,counts
# Separate whitespace between generated fragments to prevent alphabetic control-word concatenation.
# Balanced fixed templates instead of nested-dollar grammar; use independent counts from constructors.
def gen(depth=0):
 if depth>3 or rng.random()<.25:return rng.choice(['x ',r'\alpha ',r'\% ',r'\{ ',r'% ignored \left( }'+'\n']),[0,0,0,0,0]
 k=rng.randrange(6);x,a=gen(depth+1);y,b=gen(depth+1);v=[u+w for u,w in zip(a,b)]
 q=[('{','}'),(r'\begin{foo}',r'\end{foo}'),(r'\left[',r'\right)'),(r'\(',r'\)'),('(',')'),('','')][k]
 if k<5:v[k]+=1
 return q[0]+' '+x+' '+y+' '+q[1]+' ',v
for _ in range(150):
 t,v=gen();cases.append(t);expected.append((dict(zip(['brace','environment','sized','math','literal'],v)),[],False))
cases.extend([r'\begin{a}\end{b}',r'\left x',r'\middle|',r'\begin align',r'\verb|{| {',r'\begin{align}\left(a&b\right)\end{align}',r'[0,1)',r'\[x',r'\left. x \right|'])
expected.extend([
 (None,['mismatch','unclosed'],False),(None,['delimiter'],False),(None,['middle'],False),(None,['environment-syntax'],False),(None,['unsupported'],True),(None,['alignment-boundary'],False),(None,['literal-mismatch'],False),(None,['unclosed'],False),(dict(brace=0,environment=0,sized=1,math=0,literal=0),[],False)
])
cases.extend([r"\begin{a l i g n}x\end{align}", "\\begin{ali\ngn}x\\end{align}"])
expected.extend([(None,['environment-syntax','mismatch'],False)]*2)
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(M.audit)))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for i,(r,(c,iss,st))in enumerate(zip(o,expected)):
 assert [x['code']for x in r['issues']]==iss and r['stopped']==st and (c is None or r['counts']==c),(cases[i],r,c,iss)
print(len(cases),'independently generated balanced literal/formula/environment groups and explicit malformed/stopped/align boundaries')

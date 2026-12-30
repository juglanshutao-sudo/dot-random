from fractions import Fraction as F
import random,json,subprocess
r=random.Random(291);Q=[['',[1,1,1]],['C'*128,[1000,1000,1000]],['A'*128,[1,1000,1000]]]
for i in range(160):Q.append([''.join(r.choice('ABC') for j in range(r.randint(0,128))),[r.randint(1,1000) for j in range(3)]])
R=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(([s,w])=>{let a=M.encode(s,w);return[a,M.decode(a.num,a.den,s.length,w)]}),(_,x)=>typeof x==='bigint'?String(x):x))"],input=json.dumps(Q).encode()))
for (s,w),(z,d) in zip(Q,R):
 lo=F(0);hi=F(1);total=sum(w)
 assert d['text']==s and d['trace']==z['trace']
 for c,st in zip(s,z['trace']):
  i='ABC'.index(c);width=hi-lo;hi=lo+width*F(sum(w[:i+1]),total);lo=lo+width*F(sum(w[:i]),total)
  assert st['symbol']==c and F(int(st['lo']),int(st['scale']))==lo and F(int(st['hi']),int(st['scale']))==hi
 code=F(int(z['num']),int(z['den']));assert code==(lo+hi)/2 and lo<=code<hi
print('PASS',len(Q),'independent exact Fraction arithmetic intervals, all traces and lossless midpoint decode, max 128 chars')

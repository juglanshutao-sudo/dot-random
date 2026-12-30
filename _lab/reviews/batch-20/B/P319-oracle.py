import json,subprocess,itertools,random
rng=random.Random(319)
def enc(s):
 t=s+'$';rot=sorted((t[i:]+t[:i],i) for i in range(len(t)));return ''.join(x[-1] for x,i in rot),rot
strings=['','a','banana','AAAA','   ','a b','0$'.replace('$','')]+[''.join(rng.choice('ab AB09') for _ in range(rng.randrange(0,55))) for i in range(150)]+['a'*256,' '*256]
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(s=>{let e=M.encode(s);return [e,M.decode(e.bwt)]})))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(strings).encode()))
for s,(e,d) in zip(strings,out):
 bwt,rot=enc(s);assert e['bwt']==bwt and e['rot']==[dict(start=i,value=x) for x,i in rot]
 # independent inverse by table reconstruction
 table=['']*len(bwt)
 for _ in range(len(bwt)):table=sorted(c+t for c,t in zip(bwt,table))
 assert [x for x in table if x.endswith('$')]==[s+'$'] and d['text']==s
 # independent LF as row for cyclic left-character prepend
 for i,x in enumerate(rot):
  rr=x[0][-1]+x[0][:-1];assert rot[d['lf'][i]][0]==rr
# every small text over 'a','b',' ' maps uniquely; enumerate every candidate BWT with single $
valid={}
for n in range(5):
 for seq in itertools.product('ab ',repeat=n):
  s=''.join(seq);valid[enc(s)[0]]=s
candidates=[]
for n in range(5):
 for seq in itertools.product('ab ',repeat=n):
  for i in range(n+1):candidates.append(''.join(seq[:i])+'$'+''.join(seq[i:]))
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(s=>{try{return M.decode(s).text}catch{return null}})))"
res=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(candidates).encode()))
assert res==[valid.get(s) for s in candidates]
print('PASS',len(strings),'independent rotations/table inversion incl max256,',len(candidates),'candidate transforms exhaustive valid/invalid')

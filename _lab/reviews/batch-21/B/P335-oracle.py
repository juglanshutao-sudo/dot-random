import json,random,subprocess
rng=random.Random(31)
Q=[[[9*10**29]*128,[-9*10**29]*128],[[0],[0]],[[0,1],[-1]],[[1]*128,[1]]]
for j in range(140):Q.append([[rng.randrange(-10**30+1,10**30) for i in range(rng.randrange(1,129))] for k in range(2)])
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(([a,b])=>M.solve(a.map(BigInt),b.map(BigInt))),(_,x)=>typeof x==='bigint'?x.toString():x))"],input=json.dumps([[[str(v) for v in ar] for ar in q] for q in Q]).encode()))
for (a,b),o in zip(Q,out):
 c=[sum(a[i]*b[k-i] for i in range(len(a)) if 0<=k-i<len(b)) for k in range(len(a)+len(b)-1)]
 assert list(map(int,o['school']))==c==list(map(int,o['kara']))
 p=1<<(max(len(a),len(b))-1).bit_length()
 assert p==o['pad'] and o['schoolStats']['mul']==len(a)*len(b) and o['karaStats']['mul']==3**(p.bit_length()-1)
print('PASS',len(Q),'independent exact integer coefficient convolution and multiplication counts; 128×128 ×30 digit extremes')

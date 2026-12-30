import json,subprocess,itertools
# Independent Hamming generator matrix columns, parity values by direct plaintext equations.
def enc(n):
 a,b,c,d=map(int,n)
 first=[a^b^d,a^c^d,a,b^c^d,b,c,d]
 return ''.join(map(str,first+[sum(first)%2]))
data=[f'{n:04b}'for n in range(16)]
code={enc(d):d for d in data}
assert min(sum(a!=b for a,b in zip(x,y))for x,y in itertools.combinations(code,2))==4
allwords=[f'{i:08b}'for i in range(256)]
js="""const M=require('./model');let [d,x]=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify([d.map(M.encode),x.map(M.decode)]))"""
c,o=json.loads(subprocess.run(['node','-e',js],input=json.dumps([data,allwords]),text=True,check=True,capture_output=True).stdout)
assert c==list(code)
counts={}
for word,r in zip(allwords,o):
 dist=[(sum(a!=b for a,b in zip(word,x)),x)for x in code];m=min(d for d,_ in dist);status={0:'clean',1:'single',2:'double'}[m];counts[status]=counts.get(status,0)+1
 assert r['status']==status
 if m<2:
  cand=[x for d,x in dist if d==m];assert len(cand)==1;x=cand[0];assert r['corrected']==x and r['data']==code[x];assert r['index']==(None if m==0 else next(i for i,(a,b)in enumerate(zip(word,x))if a!=b))
 else:assert r['corrected'] is None and r['data'] is None and r['index'] is None
# Important not equivalent to true physical error counts >2. Enumerate original words and all up to two flips.
for x,d in code.items():
 for j in range(0,3):
  for err in itertools.combinations(range(8),j):
   w=''.join(str(int(b)^(i in err))for i,b in enumerate(x));r=o[int(w,2)]
   assert r['status']==['clean','single','double'][j]
   if j<2:assert r['data']==d
print('All 256 receive words via independent nearest-codeword oracle',counts,'and all 592 <=2 flips checked; minimum code distance 4')

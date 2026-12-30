import json,subprocess,random,math
P=65537;G=3;rng=random.Random(480)
cs=[]
for i in range(72):
 n=rng.randint(1,128);m=rng.randint(1,128);cs.append([[rng.randint(-10**6,10**6)for j in range(n)],[rng.randint(-10**6,10**6)for j in range(m)]])
for n in [1,2,4,8,16,32,64,128]:
 cs.append([[65536]*n,[-65536]*n])
cs += [[[-1000000]*128,[1000000]*128],[[0]*128,[0]*128],[[1],[1]],[[-1],[2]]]
code="const m=require('./model.js');const c=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(c.map(a=>m.run(...a))))"
out=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(cs).encode()))
def dft(a,root):
 n=len(a);powers=[pow(root,k,P)for k in range(n)]
 return [sum(v*powers[(i*j)%n]for j,v in enumerate(a))%P for i in range(n)]
def br(i,k):return int(f'{i:0{k}b}'[::-1],2)if k else 0
def transform(a,r,inverse):
 n=len(a);lg=n.bit_length()-1;root=pow(G,(P-1)//n,P);root=pow(root,-1,P)if inverse else root
 assert r['root']==root and pow(root,n,P)==1 and (n==1 or pow(root,n//2,P)!=1)
 direct=dft(a,root)
 if inverse:direct=[x*pow(n,-1,P)%P for x in direct]
 assert r['values']==direct and r['butterflies']==n*lg//2
 t=r['trace'];assert t[0]['values']==a and t[1]['values']==[a[br(i,lg)]for i in range(n)]
 for stage in range(1,lg+1):
  L=1<<stage;w=pow(root,n//L,P);expected=[]
  for block in range(n//L):
   # Stage transform computes direct DFT of decimated original subsequence.
   # Bit reversed high bits identify its offset; stride n/L.
   offs=br(block,lg-stage);seq=[a[offs+j*(n//L)]for j in range(L)]
   expected+=dft(seq,w)
  assert t[stage+1]['w']==w and t[stage+1]['values']==expected
 assert len(t)==lg+2+int(inverse)
 if inverse:assert t[-1]['w']==pow(n,-1,P) and t[-1]['values']==direct
for (a,b),r in zip(cs,out):
 N=len(a)+len(b)-1;n=1<<(N-1).bit_length();assert r['n']==n and r['need']==N
 opt=[sum(a[i]*b[k-i]for i in range(max(0,k-len(b)+1),min(len(a)-1,k)+1))%P for k in range(N)]
 assert r['output']==r['oracle']==opt
 A=[x%P for x in a]+[0]*(n-len(a));B=[x%P for x in b]+[0]*(n-len(b));transform(A,r['A'],False);transform(B,r['B'],False)
 prod=[x*y%P for x,y in zip(r['A']['values'],r['B']['values'])];assert r['product']==prod;transform(prod,r['C'],True)
 assert r['C']['values']==opt+[0]*(n-N)
print('PASS',len(cs),'direct Python arbitrary-size modular convolutions, direct DFT positive and inverse roots, all bit-reversal and decimated stage transforms, exact padded zero and butterfly count')

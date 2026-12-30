import gzip,json,hashlib
raw=gzip.decompress(open('evidence/experiment.json.gz','rb').read())
assert hashlib.sha256(raw).hexdigest()==open('evidence/experiment.sha256').read().split()[0]
rows=json.loads(raw);assert len(rows)==480
for r in rows:
 s=r['seed'];keys=[]
 for i in range(r['n']):
  s=(s*1664525+1013904223)%2**32
  keys.append(s*(5 if r['type']=='few' else 1000)//2**32)
 if r['type']=='sorted':keys.sort()
 if r['type']=='reverse':keys.sort(reverse=True)
 assert keys==r['keys']
 orig=list(zip(keys,range(len(keys))))
 # independent recursive slice merges and counts, writes =2 per merged item
 def merge(a):
  if len(a)<2:return a,0,0
  m=len(a)//2;l,c1,w1=merge(a[:m]);rr,c2,w2=merge(a[m:])
  o=[];i=j=0;c=c1+c2
  while i<len(l) and j<len(rr):
   c+=1
   if l[i][0]<=rr[j][0]:o.append(l[i]);i+=1
   else:o.append(rr[j]);j+=1
  return o+l[i:]+rr[j:],c,w1+w2+2*len(a)
 expected,c,w=merge(orig);m=r['merge']
 assert expected==sorted(orig) and [(x['key'],x['id']) for x in m['items']]==expected and m['comparisons']==c and m['writes']==w and m['stable'] and m['swaps']==0
 # explicit iterative Lomuto work stack, no author code
 a=orig.copy();c=w=sw=0;stack=[(0,len(a)-1)]
 def swap(i,j):
  global sw
  if i!=j:a[i],a[j]=a[j],a[i];sw+=1
 while stack:
  l,rr=stack.pop()
  if l>=rr:continue
  c+=rr-l;p=a[rr][0];pos=l
  for j in range(l,rr):
   if a[j][0]<=p:swap(pos,j);pos+=1
  swap(pos,rr);stack.extend([(pos+1,rr),(l,pos-1)])
 q=r['quick'];assert [(x['key'],x['id']) for x in q['items']]==a
 assert sorted(a)==sorted(orig) and [x[0] for x in a]==sorted(keys)
 assert q['comparisons']==c and q['swaps']==sw and q['writes']==2*sw and q['stable']==(a==expected)
print('PASS 480 streams, exact lists / stability / comparison-write-swap counts from independent sliced merge and iterative Lomuto')

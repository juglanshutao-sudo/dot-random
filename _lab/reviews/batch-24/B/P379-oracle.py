from collections import Counter
from pathlib import Path
import json,gzip
p=Path('evidence/experiment.json');R=json.loads(p.read_text() if p.exists() else gzip.decompress(Path(str(p)+'.gz').read_bytes()))
assert len(R)==144
A=['robot','sensor','motor','camera'];B=['checks','moves','reads','maps'];C=['机器人','传感器','电机','相机'];D=['检查','移动','读取','测量']
N=0;M=0
for r in R:
 s=r['seed'];sent=[]
 for i in range(24):
  choices=[]
  for v in [A,B,C,D]:
   s=(1664525*s+1013904223)%2**32;choices.append(v[s>>30])
  a,b,c,d=choices;t=r['profile']
  sent.append(f'{a} {b} {a} log {i}' if t=='en' else f'{c}{d}{c}记录{i}' if t=='zh' else f'{c} {a} {d} {b} 🙂 {i}')
 assert r['train']==sent[:16] and r['heldout']==sent[16:] and len(set(sent))==24
 arr=[list(x.encode()) for x in sent];vocab=[bytes([i]) for i in range(256)];merges=[]
 def merge(s,p,id):
  out=[];it=0
  while it<len(s):
   if tuple(s[it:it+2])==p:out.append(id);it+=2
   else:out.append(s[it]);it+=1
  return out
 for k in range(r['budget']):
  counts=Counter((a,b) for x in arr[:16] for a,b in zip(x,x[1:]))
  if not counts:break
  pair=min(counts,key=lambda v:(-counts[v],v));cnt=counts[pair]
  if cnt<2:break
  id=len(vocab);a,b=pair;vocab.append(vocab[a]+vocab[b]);merges.append([a,b,id,cnt]);arr=[merge(x,pair,id) for x in arr]
 assert merges==r['merges'] and r['trainTokens']==arr[:16] and r['heldoutTokens']==arr[16:]
 for text,tokens in zip(sent,arr):assert b''.join(vocab[v] for v in tokens).decode()==text
 assert r['vocabCount']==len(vocab) and r['addedPayload']==sum(map(len,vocab[256:]))
 assert r['trainBytes']==sum(len(s.encode()) for s in sent[:16]) and r['heldoutBytes']==sum(len(s.encode()) for s in sent[16:])
 assert r['trainCount']==sum(map(len,arr[:16])) and r['heldoutCount']==sum(map(len,arr[16:]))
 N+=len(sent);M+=len(merges)
print('PASS all 144 independently seeded corpora, Counter lexicographic BPE merges',M,'all',N,'training and heldout token reconstruction')

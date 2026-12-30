import json,gzip,collections
from pathlib import Path
p=Path(__file__).parent/'evidence';f=p/'experiment.json';rows=json.loads(f.read_text() if f.exists() else gzip.decompress((p/'experiment.json.gz').read_bytes()));assert len(rows)==144
def merge(s,a,b,new):
 out=[];i=0
 while i<len(s):
  if s[i:i+2]==[a,b]:out.append(new);i+=2
  else:out.append(s[i]);i+=1
 return out
for r in rows:
 st=r['seed'];texts=[]
 for i in range(24):
  vals=[]
  for v in [['robot','sensor','motor','camera'],['checks','moves','reads','maps'],['机器人','传感器','电机','相机'],['检查','移动','读取','测量']]:
   st=(1664525*st+1013904223)%2**32;vals.append(v[int(st/2**32*len(v))])
  x,y,z,w=vals;texts.append(f'{x} {y} {x} log {i}' if r['profile']=='en' else f'{z}{w}{z}记录{i}' if r['profile']=='zh' else f'{z} {x} {w} {y} 🙂 {i}')
 assert texts[:16]==r['train'] and texts[16:]==r['heldout'] and not set(r['train'])&set(r['heldout'])
 train=[list(s.encode()) for s in r['train']];test=[list(s.encode()) for s in r['heldout']]
 vocab=[bytes([i]) for i in range(256)];merges=[]
 for k in range(r['budget']):
  counts=collections.Counter(pair for seq in train for pair in zip(seq,seq[1:]))
  if not counts:break
  a,b=min(counts,key=lambda pair:(-counts[pair],pair))
  if counts[a,b]<2:break
  new=len(vocab);merges.append([a,b,new,counts[a,b]]);vocab.append(vocab[a]+vocab[b]);train=[merge(s,a,b,new) for s in train];test=[merge(s,a,b,new) for s in test]
 assert merges==r['merges'] and train==r['trainTokens'] and test==r['heldoutTokens']
 for s,t in zip(texts,train+test):assert b''.join(vocab[i] for i in t).decode()==s
 assert sum(map(len,train))==r['trainCount'] and sum(map(len,test))==r['heldoutCount']
 assert len(vocab)==r['vocabCount'] and sum(map(len,vocab[256:]))==r['addedPayload']
print(f'PASS {len(rows)} independent Python seed, training pair frequencies/tie, exact heldout and train encodings, vocabulary byte expansion')

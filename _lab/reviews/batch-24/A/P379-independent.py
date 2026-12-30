import json,sys,gzip,hashlib,subprocess
from pathlib import Path
from collections import Counter
import numpy as np
p=Path(sys.argv[1]);raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes()) if (p/'evidence/experiment.json.gz').exists() else (p/'evidence/experiment.json').read_bytes();rows=json.loads(raw)
for f in (p/'evidence').glob('*sha*'):assert hashlib.sha256(raw).hexdigest() in f.read_text()
def source(r):
 s=r['seed'];rows=[]
 def pick(a):
  nonlocal s
  s=(1664525*s+1013904223)%2**32;return a[s*len(a)//2**32]
 for i in range(24):
  x=pick(['robot','sensor','motor','camera']);y=pick(['checks','moves','reads','maps']);z=pick(['机器人','传感器','电机','相机']);w=pick(['检查','移动','读取','测量'])
  rows.append(f'{x} {y} {x} log {i}'if r['profile']=='en'else f'{z}{w}{z}记录{i}'if r['profile']=='zh'else f'{z} {x} {w} {y} 🙂 {i}')
 assert rows[:16]==r['train'] and rows[16:]==r['heldout'] and len(set(rows))==24
def merge(seq,a,b,new):
 # compute eligible pairs as vector boolean first; then select leftmost disjoint intervals.
 q=np.array(seq,dtype=np.int64)
 if len(q)<2:return list(seq)
 pos=np.flatnonzero((q[:-1]==a)&(q[1:]==b));selected=[];last=-2
 for i in pos:
  if i>last+1:selected.append(int(i));last=i
 left=set(selected);right={i+1 for i in selected};return [new if i in left else int(v)for i,v in enumerate(q)if i not in right]
def train(lines,budget):
 seq=[list(x.encode())for x in lines];vocab={i:bytes([i])for i in range(256)};merges=[]
 for i in range(budget):
  chunks=[np.array(q[:-1],dtype=np.int64)*512+np.array(q[1:],dtype=np.int64)for q in seq if len(q)>1]
  if not chunks:break
  keys,counts=np.unique(np.concatenate(chunks),return_counts=True)
  k=int(keys[np.argmax(counts)]);n=int(counts.max());a,b=divmod(k,512)
  if n<2:break
  token=256+i;merges.append([a,b,token,n]);vocab[token]=vocab[a]+vocab[b];seq=[merge(q,a,b,token)for q in seq]
 return merges,vocab
def check(r):
 m,v=train(r['train'],r['budget']);assert m==r['merges']
 for side in ['train','heldout']:
  s=r[side];tokens=[]
  for row in s:
   q=list(row.encode())
   for a,b,i,n in m:q=merge(q,a,b,i)
   assert b''.join(v[x]for x in q).decode()==row;tokens.append(q)
  assert r[side+'Tokens']==tokens and r[side+'Bytes']==sum(len(x.encode())for x in s) and r[side+'Count']==sum(map(len,tokens))
 assert r['vocabCount']==len(v) and r['addedPayload']==sum(len(v[i])for i in range(256,len(v)))
for r in rows:source(r);check(r)
assert len(rows)==144
extra=[(lines,b)for lines in [[''],['aaaaaa'],['中🙂中🙂','中🙂中🙂'],['\ufeffx\u0000','\ufeffx\u0000'],['A'*500]*4]for b in [0,48]]
(p/'a-inputs.json').write_text(json.dumps(extra,ensure_ascii=False))
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model');console.log(JSON.stringify(require('./a-inputs.json').map(([a,b])=>{let m=M.train(a,b);return {m,enc:a.map(s=>M.encode(s,m)),dec:a.map(s=>M.decode(M.encode(s,m),m))}})))"],cwd=p))
for (lines,b),r in zip(extra,out):
 m,v=train(lines,b);assert m==r['m']['merges'] and list(map(list,v.values()))==r['m']['vocab'] and r['dec']==lines
print(len(rows),'raw+',len(extra),'edge, independent NumPy pair counting/max/tie/disjoint replacements, exact UTF8 reconstruction & heldout token IDs/Payload/counts PASS')

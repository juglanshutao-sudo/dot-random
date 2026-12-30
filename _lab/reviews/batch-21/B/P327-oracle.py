import json,gzip,hashlib,csv,numpy as np
from pathlib import Path
raw=gzip.decompress(Path('evidence/raw.json.gz').read_bytes())
assert hashlib.sha256(raw).hexdigest()==Path('evidence/raw.sha256').read_text().split()[0]
rows=json.loads(raw);assert len(rows)==30
wins=loss=ties=0
for r in rows:
 pix=[];s=r['seed']
 def rand():
  global s
  s=(1664525*s+1013904223)%2**32
  return s/2**32
 for y,x in np.ndindex((16,16)):
  if r['kind']=='flat':p=[s,255-s,128]
  elif r['kind']=='gradient':p=[17*x,17*y,int(rand()*256)]
  elif r['kind']=='clusters':p=[min(255,max(0,v+int(rand()*41)-20)) for v in [[25,25,220],[230,30,35],[20,225,50],[225,220,40]][int(x>=8)+2*int(y>=8)]]
  else:p=[255*int(x%4>=2),255*int(y%4>=2),63*int(rand()*5)]
  pix.append(p)
 assert pix==r['pixels']
 P=np.array(pix);K=r['K']
 def score(palette):
  D=((P[:,None,:]-np.array(palette)[None,:,:])**2).sum(2)
  return D.argmin(1).tolist(),int(D.min(1).sum())
 def center(g):return ((g.sum(0)*2+len(g))//(2*len(g))).tolist()
 boxes=[P]
 while len(boxes)<K:
  spans=[np.ptp(g,axis=0) for g in boxes]
  i=max(range(len(boxes)),key=lambda i:spans[i].max());channel=spans[i].argmax()
  ordered=sorted(map(tuple,boxes[i]),key=lambda p:(p[channel],p))
  cut=min((i for i in range(1,len(ordered)) if ordered[i-1]!=ordered[i]),key=lambda i:(abs(i-len(ordered)/2),i))
  boxes[i:i+1]=[np.array(ordered[:cut]),np.array(ordered[cut:])]
 median=[center(g) for g in boxes]
 U=list(dict.fromkeys(map(tuple,pix)));s=r['seed']; palette=[U[int(rand()*len(U))]]
 while len(palette)<K:
  palette.append(max(U,key=lambda p:min(sum((a-b)**2 for a,b in zip(p,c)) for c in palette)))
 hist=[]
 for i in range(30):
  ids,sse=score(palette);hist.append(sse);ids=np.array(ids)
  nextp=[tuple(center(P[ids==j])) if np.any(ids==j) else tuple(palette[j]) for j in range(K)]
  if nextp==palette:break
  palette=nextp
 assert list(map(list,palette))==r['kmeans']['palette'] and median==r['median']['palette']
 assert hist==r['kmeans']['history'] and len(hist)==r['kmeans']['iterations']
 for key,pal in [('kmeans',palette),('median',median)]:
  idx,sse=score(pal);m=r[key]
  assert len(set(map(tuple,pal)))==K and idx==m['indices'] and sse==m['sse'] and abs(sse/(3*256)-m['mse'])<1e-12
 a=r['kmeans']['sse'];b=r['median']['sse'];wins+=a<b;loss+=a>b;ties+=a==b
print('PASS 30 full independent generated source, median split, Lloyd, 15360 pixel assignments, exact SSE; wins/loss/ties',wins,loss,ties)

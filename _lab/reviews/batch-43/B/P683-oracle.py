import gzip,json,hashlib,numpy as np
from collections import defaultdict,Counter
def stats(a,row):
 d=a['dpr'];x=a['x'];w=a['w'];assert len(row)==64*d and a['left']==10+x and a['width']==w
 assert a['computedBorder']==(0 if a['border']==0 else 1)
 row=np.asarray(row,dtype=int);assert (row>=0).all() and (row<=255).all() and np.all(row[0]==255)and np.all(row[-1]==255)
 mask=(row!=255).any(axis=1);non=np.where(mask)[0];assert len(non) and mask[non[0]:non[-1]+1].all()
 edge=max(abs(non[0]-d*(10+x)),abs(non[-1]+1-d*(10+x+w)))
 assert edge<=2,(a,edge)
 cnt=Counter(map(tuple,row));mixed=len(row)-cnt[(255,255,255)]-cnt[(0,0,0)]-cnt[(192,48,64)]
 if x==0 and w==20:
  assert non[0]==10*d and non[-1]+1==30*d and mixed==0
  assert cnt[(192,48,64)]==2*d*a['computedBorder'] and cnt[(0,0,0)]==(20-2*a['computedBorder'])*d
 return float(edge),mixed,cnt
def archived():
 raw=gzip.open('evidence/raw.json.gz','rb').read();assert hashlib.sha256(raw).hexdigest()==open('evidence/raw.sha256').read().strip();return json.loads(raw)['cases']
if __name__=='__main__':
 rs=archived();assert len(rs)==256;mx=0;groups=defaultdict(int);pairs={}
 for c in rs:
  a=c['record'];edge,mixed,cnt=stats(a,c['row']);mx=max(mx,edge);groups[a['dpr'],a['method'],a['x']==0]+=mixed
  k=(c['viewport'],a['dpr'],a['x'],a['w'],a['border']);pairs.setdefault(k,{})[a['method']]=c['row']
 print('PASS 256 archive hashed native scanlines; independent geometry, border CSS observable snap, contiguous visible extent and integer color strip widths; max physical edge delta',mx)
 print('mixed pixels grouped',dict(groups),'left/translate differed',sum(v['left']!=v['translate']for v in pairs.values()),'of',len(pairs))

import sys,json,subprocess,itertools
from pathlib import Path
p=Path(sys.argv[1]);js="const M=require('./core');console.log(JSON.stringify(Array.from({length:4},(_,i)=>{let p=M.level(i);return [p,M.solve(p)]})))"
data=json.loads(subprocess.check_output(['node','-e',js],cwd=p,text=True));out=[]
N=16;FULL=(1<<16)-1;L=0x1111;R=0x8888
def neighbors(mask):return (((mask&~R)<<1)|((mask&~L)>>1)|(mask<<4)|(mask>>4))&FULL
def sight(mask,i):
 if mask>>i&1:return 0
 x=i%4;y=i//4;c=1
 for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)):
  a,b=x+dx,y+dy
  while 0<=a<4 and 0<=b<4 and not(mask>>(b*4+a)&1):c+=1;a+=dx;b+=dy
 return c
valid=[]
for black in range(1<<16):
 if neighbors(black)&black:continue
 white=FULL^black
 if not white:continue
 seen=white&-white
 while True:
  v=seen|(neighbors(seen)&white)
  if v==seen:break
  seen=v
 if seen==white:valid.append(black)
for P,sol in data:
 ans=[[m>>i&1 for i in range(16)] for m in valid if all(not v or sight(m,i)==v for i,v in enumerate(P['clues']))]
 assert len(ans)==1 and ans==sol;out.append(dict(clues=P['clues'],solution=ans[0]));print('four by four unique via enumerate 65536 mask shape & visibility')
print('valid shape masks',len(valid));print(json.dumps(out))

import sys,json,itertools,subprocess
from pathlib import Path
p=Path(sys.argv[1])
lines=[{i*3+j for j in range(3)} for i in range(3)]+[{i+3*j for j in range(3)} for i in range(3)]+[{0,4,8},{2,4,6}]
def win(b,p):return any(all(b[i]==p for i in l) for l in lines)
def moves(b,p):
 if sum(x!=0 for x in b)<6:return [[i] for i,x in enumerate(b) if not x]
 return [[i,j] for i,x in enumerate(b) if x==p for j,y in enumerate(b) if not y and max(abs(i//3-j//3),abs(i%3-j%3))==1 and (i//3==j//3 or i%3==j%3 or i==4 or j==4)]
seen={((0,)*9,1)};queue=list(seen);alltrans=[]
for b,turn in queue:
 for m in moves(b,turn):
  z=list(b)
  if len(m)==2:z[m[0]]=0
  z[m[-1]]=turn
  t=3-turn;n=sum(x!=0 for x in z);phase='slide' if n==6 else 'place'
  result='win'+str(turn) if win(z,turn) else 'blocked' if phase=='slide' and not moves(z,t) else ''
  alltrans.append([list(b),turn,m,z,t,phase,result])
  key=(tuple(z),t)
  if not result and key not in seen:seen.add(key);queue.append(key)
script='''const M=require('./core.js'),fs=require('fs'),rows=JSON.parse(fs.readFileSync(0,'utf8'));for(const [b,t,m,z,turn,phase,res] of rows){let g={board:b,turn:t,phase:b.filter(Boolean).length===6?'slide':'place',result:'',seen:{},previous:null};let h=m.length===1?M.place(g,...m):M.slide(g,...m);if(JSON.stringify(h.board)!==JSON.stringify(z)||h.turn!==turn||h.phase!==phase||h.result!==res||M.undo(h)!==g)throw Error(JSON.stringify([b,t,m,h]));}console.log(rows.length)'''
out=subprocess.check_output(['node','-e',script],input=json.dumps(alltrans).encode(),cwd=p)
assert int(out)==len(alltrans);print('PASS',len(seen),'reachable nonterminal states',len(alltrans),'transitions, independent coordinate graph and line wins, blocked/undo; history cycles UI test separately')

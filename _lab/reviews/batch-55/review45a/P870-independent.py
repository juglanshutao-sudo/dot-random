from pathlib import Path
import sys,runpy,hashlib,json,subprocess,random
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
ns=runpy.run_path(str(Path(__file__).with_name('kalah-oracle.py')));start,legal,sow=[ns[k] for k in ['start','legal','sow']]
r=random.Random(773);cases=[];ex=[];cap=extra=tie=0
for _ in range(180):
 b=start();t=0;done=False;n=0
 while not done:
  i=r.choice(legal(b,t));cases.append([b,t,i]);v,T,done,last,gain=sow(b,t,i);ex.append([legal(b,t),v,T,done,last,gain])
  assert sum(v)==48;cap+=gain>0;extra+=not done and T==t;b,t=v,T;n+=1;assert n<1000
 tie+=b[6]==b[13]
# arbitrary finite states with >13 beans in a pit exercise the bulk laps and wrap-around.
for b,t,i in [( [24,0,0,0,0,0,0,4,4,4,4,4,4,0],0,0),([4]*6+[0]+[24,0,0,0,0,0,0],1,7)]:
 cases.append([b,t,i]);v,T,done,last,gain=sow(b,t,i);ex.append([legal(b,t),v,T,done,last,gain])
js="let m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(([b,t,i])=>{let s={b,turn:t,done:false,last:null,gain:0,reason:''},v=m.play(s,i);return [m.moves(s),v.b,v.turn,v.done,v.last,v.gain]})))"
for i in range(0,len(cases),200):
 out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve()),json.dumps(cases[i:i+200])]))
 assert out==ex[i:i+200],(i,next((j for j,(a,b) in enumerate(zip(out,ex[i:i+200])) if a!=b),None))
assert cap and extra and tie
print('180 completed fresh rounds,',len(cases),'transition cases; captures',cap,'extra turns',extra,'ties',tie,'and two >13 bean wrap tests')

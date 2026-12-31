from pathlib import Path
import runpy,sys,json,subprocess,hashlib,random
p=Path(sys.argv[1]);print(hashlib.sha256((p/'index.html').read_bytes()).hexdigest())
s=runpy.run_path(str(Path(__file__).with_name('nurimisaki-oracle.py')));solve,catalog=[s[k] for k in ['solve','catalog']]
levels=json.loads((p/'levels.json').read_text());rng=random.Random(853);cases=levels[:]
D=catalog(4,4);keys=list(D)
for _ in range(120):
 if rng.random()<.6:
  e,v=rng.choice(D[rng.choice(keys)]);clues={str(i):c if rng.random()<.6 else 0 for i,c in e.items()}
 else:clues={str(i):rng.randint(0,5) for i in rng.sample(range(16),rng.randint(0,7))}
 cases.append(dict(w=4,h=4,clues=clues))
js="const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(process.argv[2]).map(m.solve)))"
v=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve()),json.dumps(cases)]));tot=[0,0,0]
for i,(l,a) in enumerate(zip(cases,v)):
 S=solve(l)
 assert len(a)==min(2,len(S))
 assert all(tuple(x) in S for x in a)
 if i<4:assert len(S)==1 and tuple(l['solution'])==S[0]
 else:tot[min(2,len(S))]+=1
print('4 exact unique and 120 fresh board clues impossible/unique/multiple=',tot)
print('independently cataloged connected no-monochrome-2x2 white patterns',sum(map(len,D.values())),sum(map(len,catalog(4,5).values())))

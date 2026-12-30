import itertools,random,json,subprocess
rng=random.Random(43)
sizes=[[2,2],[2,5],[5,5],[3,3,3],[3,4,2,2],[2]*6]+[[rng.randrange(2,5)for _ in range(rng.randrange(2,6))]for _ in range(70)]
cases=['\n'.join(f'P{i}:'+','.join(str(x)for x in range(n))for i,n in enumerate(sz))for sz in sizes]
js="""const M=require('./model');const d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(s=>{let p=M.parse(s),g=M.generate(p);return{g,minus:M.cover(p,g.rows.slice(1))}})))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for sz,x in zip(sizes,o):
 pairs=list(itertools.combinations(range(len(sz)),2))
 U={(i,j,a,b)for i,j in pairs for a in range(sz[i])for b in range(sz[j])}
 rows=x['g']['rows'];allrows=list(itertools.product(*(range(k)for k in sz)))
 assert x['g']['full']==len(allrows)
 # Independent pair set cover (greedy optimal per step, lexicographic tie) via set operations.
 def keys(row):return {(i,j,row[i],row[j])for i,j in pairs}
 candidates=[keys(row)for row in allrows];missing=set(U)
 for row in rows:
  scores=[len(missing&a)for a in candidates];best=max(scores);idx=scores.index(best);assert tuple(row)==allrows[idx];missing-=keys(row)
 assert not missing and x['g']['cover']==dict(total=len(U),covered=len(U),missing=[])
 rem=U-set.union(set(),*(keys(row)for row in rows[1:]))
 mapped={tuple((f'P{i}',str(a),f'P{j}',str(b)))for i,j,a,b in rem}
 assert set(tuple(z)for z in x['minus']['missing'])==mapped and x['minus']['covered']==len(U)-len(rem)
print(len(sizes),'parameter sets independent complete pair universe and greedy step choices; all rows complete coverage, deleted first fixture missing pairs exact')

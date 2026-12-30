import sys,json,subprocess,random
from pathlib import Path
p=Path(sys.argv[1])
js="const m=require(process.argv[1]);console.log(JSON.stringify(m.levels.map(l=>{let s=m.make(...l);return {l,s,valid:m.valid(l[0],m.endpoints(s),s,true)}})))"
rows=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())]))
for r in rows:
 n,seed,count=r['l'];paths=r['s']
 assert r['valid'] and len(paths)==count and sorted(x for path in paths for x in path)==list(range(n*n))
 assert all(len(path)>=3 and all(abs(a%n-b%n)+abs(a//n-b//n)==1 for a,b in zip(path,path[1:])) for path in paths)
 print(n,seed,'paths',list(map(len,paths)),'covers',n*n)
 # all valid truncated paths should be accepted partial, none can be complete
# Add independent invalid/valid test inputs generated from frozen paths.
cases=[];expected=[]
for r in rows:
 n,_,count=r['l'];s=r['s'];ends=[[x[0],x[-1]] for x in s]
 cases.append([n,ends,[x[::-1] for x in s],True]);expected.append(True)
 for k in range(count):
  a=[x[:] for x in s];a[k]=a[k][:-1];cases.append([n,ends,a,True]);expected.append(False);cases.append([n,ends,a,False]);expected.append(True)
  a=[x[:] for x in s];a[k][1]=a[k][0];cases.append([n,ends,a,False]);expected.append(False)
  a=[x[:] for x in s];a[k][1]=s[(k+1)%count][0];cases.append([n,ends,a,False]);expected.append(False)
js="const m=require(process.argv[1]);console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>m.valid(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())],input=json.dumps(cases).encode()))
assert out==expected
print(len(cases),'adversarial partial/complete/reversed paths matched independent rule expectations')

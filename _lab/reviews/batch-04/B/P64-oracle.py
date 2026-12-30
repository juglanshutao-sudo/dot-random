"""Independent critical path and timing windows from path enumeration, not Kahn sweeps."""
import json,subprocess,random
rng=random.Random(64);cases=[]
for i in range(100):
 n=rng.randrange(1,13);ids=[f'K{j}' for j in range(n)];tasks=[dict(id=id,duration=rng.randrange(1,40),deps=[x for x in ids[:j] if rng.random()<.35])for j,id in enumerate(ids)];rng.shuffle(tasks);cases.append(tasks)
for i in range(20):
 tasks=[dict(id='A',duration=1,deps=['C']),dict(id='B',duration=2,deps=['A']),dict(id='C',duration=3,deps=['B']),dict(id='D',duration=4,deps=['A']),dict(id='I',duration=9,deps=[])]
 if i%2:tasks+=[dict(id='X',duration=5,deps=['I']),dict(id='Y',duration=8,deps=['X','D'])]
 rng.shuffle(tasks);cases.append(tasks)
r=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js'),fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(M.solve)))"],input=json.dumps(cases).encode()))
for tasks,out in zip(cases,r):
 m={t['id']:t for t in tasks};nexts={id:[t['id']for t in tasks if id in t['deps']]for id in m}
 if not out['valid']:
  # identify directed cycles and reachable blocked nodes from graph, independent of Kahn
  def reach(v):
   seen=set();todo=nexts[v][:]
   while todo:
    x=todo.pop()
    if x not in seen:seen.add(x);todo.extend(nexts[x])
   return seen
  cyc={v for v in m if v in reach(v)};blocked=set().union(cyc,*(reach(v)for v in cyc));assert set(out['blocked'])==blocked and len(out['cycle'])>2;assert out['cycle'][0]==out['cycle'][-1] and all(b in nexts[a]for a,b in zip(out['cycle'],out['cycle'][1:]));continue
 def paths(start,edges):
  yield [start]
  for v in edges[start]:
   for rest in paths(v,edges):yield [start]+rest
 def weight(path):return sum(m[v]['duration']for v in path)
 prev={x:t['deps']for x,t in m.items()};total=max(weight(p)for v in m for p in paths(v,nexts));assert total==out['duration']
 assert set(out['order'])==set(m) and all(out['order'].index(v)<out['order'].index(t['id'])for t in tasks for v in t['deps']);assert weight(out['path'])==total and all(b in nexts[a]for a,b in zip(out['path'],out['path'][1:]))
 for t in out['tasks']:
  id=t['id'];dur=m[id]['duration'];earliest=max(weight(p)-dur for p in paths(id,prev));latest=total-max(weight(p)for p in paths(id,nexts));assert (t['es'],t['ef'],t['ls'],t['lf'],t['slack'])==(earliest,earliest+dur,latest,latest+dur,latest-earliest),(t,earliest,latest)
print('Independent enumeration: 100 shuffled DAG critical paths, all ES/EF/LS/LF/slack exact; 20 cycle cases verified real cycle edges and blocked downstream set')

import json,random,subprocess
rng=random.Random(458)
media=[('text','plain'),('text','html'),('application','json'),('image','png'),('text','x-test')]
pars=[{}, {'charset':'UTF-8'},{'charset':'utf-8'},{'level':'A'},{'level':'a'},{'level':'1','charset':'utf-8'}]
def render(row,q=None):
 (a,b),p=row;s=a+'/'+b
 for k,v in p.items():s+=';'+k+'='+v
 if q is not None:s+=';q='+f'{q/1000:.3f}'
 return s
def norm(p):return {k:(v.lower() if k=='charset' else v)for k,v in p.items()}
cases=[];expected=[]
for _ in range(150):
 offers=[(rng.choice(media),rng.choice(pars))for i in range(rng.randrange(1,13))]
 ranges=[]
 for j in range(rng.randrange(0,20)):
  mt=rng.choice(media+[('*','*'),('text','*'),('image','*'),('application','*')]);ranges.append((mt,{} if '*' in mt else rng.choice(pars),rng.choice([0,1,100,300,500,750,900,1000])))
 absent=rng.random()<.1
 header=None if absent else ', '.join(render((mt,p),q)for mt,p,q in ranges)
 if absent:ranges=[(('*','*'),{},1000)]
 offertext=[render(r)for r in offers]
 rs=[]
 for (ty,sub),p in offers:
  cand=[]
  for i,((a,b),r,q) in enumerate(ranges):
   if a not in [ty,'*'] or b not in [sub,'*'] or any(norm(p).get(k)!=v for k,v in norm(r).items()):continue
   spec=(0 if a=='*' else 1 if b=='*' else 2,len(r))
   cand.append((i,spec,q))
  cand.sort(key=lambda x:(-x[1][0],-x[1][1],x[0]))
  if cand:
   i,spec,q=cand[0];rs.append((q,i,list(spec),[x[0]for x in cand]))
  else:rs.append((0,None,None,[]))
 win=max(range(len(rs)),key=lambda i:rs[i][0]);win=win if rs[win][0]>0 else None
 cases.append([header,offertext]);expected.append((rs,win,absent))
# Explicit invalid subset cases and structural limits.
bad=[['text/html;q=.7',['text/html']],['text/html;q=1.001',['text/html']],['text/html;q=0.1234',['text/html']],['text/html;q=0.5;q=0.4',['text/html']],['text/html;q=0.6;level=1',['text/html']],['text/html;unknown=yes',['text/html']],['text/*;level=1',['text/html']],['*/html',['text/html']],['text/html;charset="utf-8"',['text/html']],['text/html;charset =utf-8',['text/html']],['text/html\n',['text/html']],['image/png,',['text/html']],['text/html',['text/*']],['*/*',['text/html;q=1']],['*/*',[]],['*/*',['text/html']*25],[','.join(['*/*']*25),['image/png']]]
code="const m=require('./model.js');const c=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(c.map(a=>{try{return m.negotiate(...a)}catch(e){return {error:e.message}}})))"
out=json.loads(subprocess.check_output(['node','-e',code],input=json.dumps(cases+bad).encode()))
for (h,offers),(rows,win,absent),r in zip(cases,expected,out):
 assert r['absent']==absent and r['winner']==win
 for i,(z,e) in enumerate(zip(r['rows'],rows)):
  assert z['candidate']==offers[i]
  assert [z[k]for k in ('q','rangeIndex','specificity','matches')]==list(e),(h,offers,z,e)
for r in out[len(cases):]:assert 'error' in r,r
print('PASS 150 independent structured Accept cases, exact overriding specificity/parameter matching/quality and first ties; 17 invalid/out-of-subset/boundary cases rejected')

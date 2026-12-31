from pathlib import Path
import os,sys,json,hashlib,random,subprocess
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]/'p781-compressed-radix-trie'
rng=random.Random(781);cases=[]
for _ in range(180):
 keys=[rng.choice(['abc','ab','🌳','文',''])+''.join(rng.choices('abcd🌳文',k=rng.randint(1,12))) for i in range(rng.randint(0,100))]
 queries=list(keys[:10])+[rng.choice(['ab','abc','🌳','文',''])+''.join(rng.choices('abcd🌳文',k=rng.randint(1,12))) for i in range(60)]
 cases.append(dict(keys=keys,queries=queries))
out=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(({keys,queries})=>{let a=M.make(keys),b=M.compress(a);return {stats:[M.stats(a),M.stats(b)],labels:[M.labels(a),M.labels(b)],q:queries.map(k=>[M.lookup(a,k),M.lookup(b,k)])}})))"],input=json.dumps(cases),text=True,cwd=p))
nq=0;largest=0
for a,z in zip(cases,out):
 keys=list(dict.fromkeys(a['keys']));ks=set(keys);pref={''};children={}
 for word in keys:
  for i in range(len(word)):
   s=word[:i];t=word[:i+1];pref.add(t);children.setdefault(s,[])
   if t not in children[s]:children[s].append(t)
 keep={s for s in pref if s=='' or s in ks or len(children.get(s,[]))!=1}
 for compressed in [False,True]:
  nodes=keep if compressed else pref
  adjacent={}
  for s in nodes:
   dest=[]
   for child in children.get(s,[]):
    v=child
    while v not in nodes:v=children[v][0]
    dest.append(v)
   adjacent[s]=dest
  expected=[(s,t[len(s):],t,t in ks) for s in nodes for t in adjacent[s]]
  actual=[(e['from'],e['label'],e['to'],e['term']) for e in z['labels'][compressed]];assert set(actual)==set(expected)
  lengths=[len(e[1]) for e in expected];assert z['stats'][compressed]==dict(nodes=len(nodes),edges=len(nodes)-1,symbols=len(pref)-1,maxLabel=max(lengths,default=0))
  for k,q in zip(a['queries'],z['q']):
   s='';cmp=0;visits=1;found=True
   while len(s)<len(k):
    match=None
    for v in adjacent[s]:
     cmp+=1
     if v[len(s)]==k[len(s)]:match=v;break
    if match is None:found=False;break
    for i in range(len(s)+1,len(match)):
     if i>=len(k):found=False;break
     cmp+=1
     if k[i]!=match[i]:found=False;break
    if not found:break
    s=match;visits+=1
   assert q[compressed]==dict(found=(found and s in ks),cmp=cmp,visits=visits)
   assert q[compressed]['found']==(k in ks);nq+=1
 largest=max(largest,len(pref)-len(keep))
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (1440,320):
  c=b.new_context(viewport={'width':width,'height':850},offline=True);t=c.new_page();err=[];remote=[];t.on('pageerror',lambda e:err.append(str(e)));t.on('request',lambda q:remote.append(q.url) if q.url.startswith(('http:','https:')) else None);t.goto((p/'index.html').as_uri())
  t.locator('#a').fill('🌳甲 🌳甲乙 abc abcd abce');t.locator('#q').fill('🌳甲 abc ab abcf');assert not t.locator('#table tr').count();t.locator('#go').click();assert t.locator('#table tbody tr').count()==4
  assert t.locator('#table tbody tr td:nth-child(2)').all_inner_texts()==['是','是','否','否']
  t.locator('#a').fill('x'*33);t.locator('#go').click();assert not t.locator('#table tr').count() and t.locator('#err').inner_text()
  assert not err and not remote and t.evaluate('document.documentElement.scrollWidth<=innerWidth+1');c.close()
 b.close()
print(len(cases),'fresh prefix-set compressed topology,',nq,'membership/comparison/visit checks; maximum node reduction',largest,'dual actual UI PASS',hashlib.sha256((p/'index.html').read_bytes()).hexdigest())

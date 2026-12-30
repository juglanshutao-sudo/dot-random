import json,datetime as dt,random,subprocess,itertools,collections
rng=random.Random(21);d0=dt.datetime(2026,12,31,tzinfo=dt.timezone.utc)
cases=[];expected=[]
for k in range(100):
 E=[]
 for i in range(rng.randrange(1,70)):
  e=dict(ts=(d0+dt.timedelta(milliseconds=rng.randrange(20))).isoformat(timespec='milliseconds').replace('+00:00','Z'),id=rng.choice(['a','b','__proto__','x','猫']),phase=rng.choice(['start','end','log']),msg=rng.choice(['','hello','中文','escaped "']))
  E.append(e)
  if rng.random()<.1:E.append(e.copy())
 text='\r\n'.join(json.dumps(e,ensure_ascii=False)for e in E);cases.append(text)
 E=[dict(**e,ms=int(dt.datetime.fromisoformat(e['ts'].replace('Z','+00:00')).timestamp()*1000),line=i+1)for i,e in enumerate(E)]
 issues=[];seen=set();groups=collections.defaultdict(list);last=None
 for e in E:
  if last is not None and e['ms']<last:issues.append(dict(code='out-of-order',line=e['line'],id=e['id']))
  last=e['ms'];key=tuple(e[z]for z in ['ms','id','phase','msg'])
  if key in seen:issues.append(dict(code='duplicate-event',line=e['line'],id=e['id']))
  seen.add(key);groups[e['id']].append(e)
 spans=[]
 for i,a in groups.items():
  endpoints={p:[e for e in a if e['phase']==p]for p in ['start','end']};S,T=endpoints['start'],endpoints['end']
  if not S and not T:continue
  if not S or not T:issues.append(dict(code='missing-endpoint',id=i,line=(S or T)[0]['line']))
  if len(S)>1 or len(T)>1:issues.append(dict(code='duplicate-endpoint',id=i,line=(S[1:2]or T[1:2])[0]['line']))
  if len(S)==len(T)==1:
   s,t=S[0]['ms'],T[0]['ms']
   if t<s:issues.append(dict(code='reversed-span',id=i,line=T[0]['line']))
   else:spans.append(dict(id=i,start=s,end=t,duration=t-s))
 expected.append(dict(events=sorted(E,key=lambda e:(e['ms'],e['line'])),spans=sorted(spans,key=lambda e:e['start']),issues=issues))
sample='{"ts":"2026-12-31T00:00:00Z","id":"x","phase":"start"}'
bad=[sample.replace('2026-12-31','2026-02-30'),sample.replace('00:00:00Z','24:00:00Z'),sample.replace('Z"','+08:00"'),sample.replace('"id":"x"','"id":123'),sample.replace('"id":"x"','"id":"x","id":"y"'),sample.replace('"id":"x"','"id":""'),sample+'\n\n',sample.replace('"phase":"start"','"phase":"END"')]
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(s=>{try{return M.audit(s)}catch(e){return null}})))"""
out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases+bad),text=True,check=True,capture_output=True).stdout)
for r,e in zip(out,expected):assert r==e,(r,e)
assert out[len(cases):]==[None]*len(bad)
print(len(cases),'random JSONL logs; Python datetime millisecond ordering + exact duplicate/group/endpoints span checks; eight invalid inputs rejected')

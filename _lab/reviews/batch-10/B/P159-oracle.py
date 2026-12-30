import random,json,subprocess
rng=random.Random(17);cases=[['','x'],['banana','ana'],['aaaaaaaa','aa'],['猫🐈猫','猫'],['abc','abcd']]
for i in range(200):
 t=''.join(rng.choices('ab猫🐈',k=rng.randrange(70)));p=''.join(rng.choices('ab猫🐈',k=rng.randrange(1,10)));cases.append([t,p])
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(([t,p])=>M.search(t,p))))"""
out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for (t,p),r in zip(cases,out):
 sa=sorted(range(len(t)),key=lambda i:t[i:])
 lo=sum(t[i:i+len(p)]<p for i in sa);hi=sum(t[i:i+len(p)]<=p for i in sa)
 positions=[i for i in range(len(t))if t.startswith(p,i)]
 assert r['sa']==sa and r['left']==lo and r['right']==hi and r['positions']==positions
 count=0
 for z in r['trace']:
  suf=t[z['start']:];pref=suf[:len(p)];cmp=(pref>p)-(pref<p);assert z['cmp']==cmp and z['m']==(z['l']+z['r'])//2 and z['start']==sa[z['m']]
  count+=next((i+1 for i,(a,b)in enumerate(zip(suf,p))if a!=b),min(len(suf),len(p)))
 assert count==r['comparisons']
print(len(cases),'independent Unicode suffix slicing sort + brute prefix positions, exact binary-search interval/trace comparisons')

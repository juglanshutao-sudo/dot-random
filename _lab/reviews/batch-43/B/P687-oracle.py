import json,subprocess,random
def ref(s,enum=False):
 from collections import defaultdict
 end={};prefix=[''];rows=[];S={''}
 for i,c in enumerate(s):
  prev=1+sum(end.values());removed=end.get(c,0);end[c]=prev;total=1+sum(end.values())
  if enum:
   S|={x+c for x in S};assert len(S)==total
  rows.append(dict(i=i,x=c,prev=str(prev),old=str(removed),total=str(total)))
 total=1+sum(end.values());return dict(total=str(total),nonempty=str(total-1),rows=rows,end=[[c,str(v)]for c,v in end.items()])
if __name__=='__main__':
 rng=random.Random(687);cases=['','猫🐈猫','a'*256,''.join(chr(0x4e00+i)for i in range(256)), 'ab'*128]+[''.join(rng.choice('abc猫🐈')for _ in range(rng.randrange(15)))for _ in range(140)]+[''.join(rng.choice('abcd甲🙂')for _ in range(rng.randrange(15,257)))for _ in range(50)]
 js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(s=>{let r=M.solve(s);return {...r,end:[...r.end]}}),(k,v)=>typeof v==='bigint'?String(v):v))"
 out=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases,ensure_ascii=False),text=True,capture_output=True,check=True).stdout)
 for s,r in zip(cases,out):assert ref(s,len(s)<=14)==r
 print('PASS 195 fresh Unicode streams incl all unique 256, repeated 256 and random up to256; literal subsequence sets for small, independent disjoint ending-character partition summation all prefixes')

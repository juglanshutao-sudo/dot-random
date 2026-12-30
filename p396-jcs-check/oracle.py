import json,subprocess,random,hashlib
from pathlib import Path
p=Path(__file__).parent
rng=random.Random(13)
rows=['{"10":-0,"2":5,"😀":"é","\ufb33":1,"a":{"z":1,"b":2}}','["\\u000f","\\n","/","\u2028"]']
for i in range(60):
 pairs=[('😀',i),('z',[True,None,'中']),('12',rng.randint(-100,100)),('2',{'b':-1,'a':0}),('\ufb33','é')];rng.shuffle(pairs);rows.append(json.dumps(dict(pairs),ensure_ascii=False))
ans=json.loads(subprocess.check_output(['node','-e',"const J=require('./model.js'),fs=require('fs'),crypto=require('crypto');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(s=>{let c=J.canon(s);return [c,crypto.createHash('sha256').update(c,'utf8').digest('hex')]})))"],cwd=p,input=json.dumps(rows),text=True))
def canon(x):
 if isinstance(x,dict):return '{'+','.join(json.dumps(k,ensure_ascii=False)+':'+canon(x[k]) for k in sorted(x,key=lambda k:k.encode('utf-16-be')))+'}'
 if isinstance(x,list):return '['+','.join(map(canon,x))+']'
 return json.dumps(x,ensure_ascii=False,separators=(',',':'))
for s,(got,h) in zip(rows,ans):
 ref=canon(json.loads(s));assert got==ref and h==hashlib.sha256(ref.encode()).hexdigest()
print(f'PASS {len(rows)} independent Python UTF16 key sorting, canonical safe integer JSON and SHA256')

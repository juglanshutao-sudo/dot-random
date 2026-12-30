import hashlib,json,random,subprocess
rng=random.Random(51)
cases=[[],[0],[255]*100,list(range(256)),[65,66,67]]+[[rng.randrange(256)for _ in range(rng.randrange(1,5000))]for _ in range(85)]
js="""const M=require('./model'),{webcrypto}=require('crypto');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));(async()=>console.log(JSON.stringify(await Promise.all(d.map(x=>M.digest(Uint8Array.from(x),webcrypto.subtle))))))()"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
assert o==[hashlib.sha256(bytes(x)).hexdigest()for x in cases]
pairs=[[f'file{i} 中文.bin',h]for i,h in enumerate(o[:40])]
expect=dict(pairs);actual=expect.copy();actual.pop(pairs[0][0]);actual[pairs[1][0]]='0'*64;actual['extra.bin']='f'*64
manifest='\r\n'.join(h.upper()+(' *'if i%2 else '  ')+k for i,(k,h) in enumerate(pairs))+'\r\n'
bad=['','z'*64+' *a','a'*64+' *../a','a'*64+' */a','a'*64+' *a\\b','a'*64+' *a\na'*64+' *a','a'*64+' * a','a'*64+' *-','a'*64+' *a\x00b','a'*64+' *a\n'+'b'*64+' *a']
js="""const M=require('./model');let [s,a,b]=JSON.parse(require('fs').readFileSync(0,'utf8'));let e=M.parse(s);console.log(JSON.stringify([Array.from(e),M.manifest(e),M.compare(e,new Map(a)),b.map(x=>{try{M.parse(x);return true}catch{return false}})]))"""
arr,ser,cmp,bb=json.loads(subprocess.run(['node','-e',js],input=json.dumps([manifest,list(actual.items()),bad]),text=True,check=True,capture_output=True).stdout)
assert arr==pairs and ser=='\n'.join(h+' *'+k for k,h in pairs)+'\n'
result=[dict(name=k,expected=h,actual=actual.get(k),status='缺文件'if k not in actual else '匹配'if actual[k]==h else '不匹配')for k,h in pairs]+[dict(name='extra.bin',expected=None,actual='f'*64,status='额外文件')]
assert cmp==result and bb==[False]*len(bad)
print(len(cases),'independent hashlib SHA-256 byte arrays, 40 manifest roundtrip/exact comparison, ten invalid filenames/lines rejected')

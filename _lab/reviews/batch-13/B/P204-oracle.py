import json,base64,random,subprocess
rng=random.Random(312);cases=[]
for k in range(160):
    d=bytes(rng.randrange(256) for _ in range(k))
    for mode in ('std','url'):
        s=(base64.b64encode(d) if mode=='std' else base64.urlsafe_b64encode(d)).decode()
        for padded in (True,False):cases.append([list(d),mode,padded,s if padded else s.rstrip('=')])
js="""const B=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(([a,m,p,s])=>[B.encode(Uint8Array.from(a),m,p),[...B.decode(s,m,p)]])))"""
actual=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
assert actual==[[x[3],x[0]] for x in cases]
bad=[['Zh==','std',True],['Zm9=','std',True],['Zg','std',True],['Zg==','std',False],['A','std',False],['Zg==\n','std',True],['+w==','url',True],['_w==','std',True],['=AAA','std',True]]
js="""const B=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>{try{B.decode(...x);return false}catch{return true}})))"""
assert all(json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(bad).encode())))
print('PASS',len(cases),'independent Python base64 canonical encodes and full byte roundtrip,',len(bad),'invalid policy/alphabet/unused bits')

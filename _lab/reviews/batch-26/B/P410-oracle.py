import json,random,subprocess,urllib.parse
r=random.Random(31);Q=[];expect=[]
for i in range(300):
 fn=''.join(r.choice('aB0%23; /\\".+_-') for j in range(r.randrange(1,30)));ext=''.join(r.choice('中🙂a+b%_ /\\é"') for j in range(r.randrange(1,30)));lang=r.choice(['','zh-CN','en','en-US']);typ=r.choice(['attachment','INLINE'])
 f='filename="'+fn.replace('\\','\\\\').replace('"','\\"')+'"' 
 e="filename*=UTF-8'"+lang+"'"+urllib.parse.quote(ext,safe='')
 mode=i%4;params=[f,e] if mode==0 else [e,f] if mode==1 else [f] if mode==2 else [e]
 Q.append(typ+' ; '+' ; '.join(params)+' ; ignored=token');expect.append(dict(type=typ.lower(),fn=fn if f in params else None,ext=ext if e in params else None,lang=lang if e in params else None,selected=ext if e in params else fn,source='filename*' if e in params else 'filename',ignored=['ignored']))
bad=['attachment; filename=a; FILENAME=b','attachment; filename*=UTF-8\'\'%FF','attachment; filename*=UTF-8\'\'%C0%80','attachment; filename*=UTF-8\'\'%0','attachment; filename*="UTF-8\'\'x"','attachment; filename*=UTF-8\'\'a*b','attachment; filename*=ISO-8859-1\'\'x','attachment; filename="a','attachment; filename=a\r\nfoo','attachment; filename=中','attachment; filename=a;','unknown; filename=x']
R=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>{try{return M.parse(x)}catch(e){return null}})))"],input=json.dumps(Q+bad).encode()))
for z,e in zip(R,expect):assert all(z[k]==v for k,v in e.items()),(z,e)
assert all(z is None for z in R[len(Q):])
print('PASS 300 independently generated RFC8187 percent encoding + quoted-string combinations; 12 malformed rejected; literal %, path warnings advisory')

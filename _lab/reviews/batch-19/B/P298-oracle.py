import json,random,subprocess,re
rng=random.Random(298);strings=['','.','..','CON','AUX.txt','con .x','COM1','COM0','COM¹','LPT³.txt','CONIN$','CONOUT$','file.','x ','a/b','a\\b','a\0','a\x01','a\x7f','😀'*128,'中'*86,'中'*85,'a'*255,'a'*256,'\ud800','\udfff']
chars=list('abcABC .<>:/\\|?*-_0129')+['字','😀','é','\u0000','\u001f']
for _ in range(200):strings.append(''.join(rng.choice(chars) for j in range(rng.randrange(0,40))))
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(M.check)))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(strings).encode()))
devices=set(['CON','PRN','AUX','NUL','CONIN$','CONOUT$']+[f'{p}{n}' for p in ['COM','LPT'] for n in list('123456789¹²³')])
for s,r in zip(strings,out):
 unicode_ok=not any(0xd800<=ord(x)<=0xdfff for x in s)
 units=len(s.encode('utf-16-le','surrogatepass'))//2;size=len(s.encode('utf8')) if unicode_ok else None
 invalidbase=s in ('','.','..')
 win_bad=invalidbase or not unicode_ok or any(ord(c)<32 or c in '<>:"/\\|?*' for c in s) or (not invalidbase and s[-1] in ' .') or s.split('.')[0].rstrip(' ').upper() in devices or units>255
 posix_bad=invalidbase or not unicode_ok or '\0' in s or '/' in s or (size is not None and size>255)
 assert bool(r['windows'])==win_bad and bool(r['posix'])==posix_bad and r['bytes']==size and r['units']==units
 assert r['ascii']==(bool(re.fullmatch(r'[A-Za-z0-9._-]+',s)) and not invalidbase)
print('PASS 226 independently generated restricted portable-name predicates, UTF8/UTF16 width and surrogate/device edges')

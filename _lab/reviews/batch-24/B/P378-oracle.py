import itertools,json,subprocess,random
r=random.Random(152)
Q=[];ref=[]
for n in [0,1,2,12,1000,10**59+7,10**60-1]:
 for a,b in itertools.product([None,0,1,2,13,10**59,10**60-1],[None,0,1,2,13,10**59,10**60-1]):
  if a is None and b is None:continue
  for method in ['GET','HEAD']:
   header='bytes='+(str(a) if a is not None else '')+'-'+(str(b) if b is not None else '')
   Q.append([str(n),header,method])
   if method=='HEAD' or (a is not None and b is not None and b<a) or (a is None and b and not n):status=200;length=str(n);cr=None
   elif (a is None and b==0) or (a is not None and a>=n):status=416;length=None;cr=f'bytes */{n}'
   else:
    lo=max(0,n-b) if a is None else a;hi=n-1 if a is None or b is None else min(n-1,b)
    status=206;length=str(hi-lo+1);cr=f'bytes {lo}-{hi}/{n}'
   ref.append((status,length,cr))
 for header in ['','meters=1-2','bytes=1-2,4-5','bytes=-','bytes=--1','bytes=0-xyz']:
  Q.append([str(n),header,'GET']);ref.append((200,str(n),None))
R=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0)).map(x=>M.decide(...x))))"],input=json.dumps(Q).encode()))
for z,v in zip(R,ref):assert (z['status'],z['length'],z['contentRange'])==v
print('PASS',len(Q),'independent Python integer interval slicing and RFC bounded policy, 60-digit exact')

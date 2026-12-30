import random,json,subprocess,datetime as dt,email.utils
rng=random.Random(91)
cases=[];expected=[]
base=dt.datetime(2026,12,31,tzinfo=dt.timezone.utc)
for i in range(180):
 shared=rng.choice([True,False]);app,delay,resident=[rng.randrange(0,150)for _ in range(3)];age=rng.randrange(0,150)
 P=dict(shared=shared,apparent=app,delay=delay,resident=resident);d={}
 for k in ['max-age','s-maxage']:
  if rng.random()<.6:d[k]=rng.randrange(0,400)
 for k in ['no-store','private','public','no-cache','must-revalidate','proxy-revalidate','foo']:
  if rng.random()<.2:d[k]=True
 h=['Age: '+str(age),'Cache-Control: '+', '.join(k if v is True else k+'="'+str(v)+'"'for k,v in d.items())]
 ex=rng.randrange(-100,400)
 if i%2==0:h.extend(['Date: '+email.utils.format_datetime(base,usegmt=True),'Expires: '+email.utils.format_datetime(base+dt.timedelta(seconds=ex),usegmt=True)])
 else:ex=None
 actual=max(app,age+delay)+resident
 if shared and 's-maxage'in d:f,source=d['s-maxage'],'s-maxage'
 elif 'max-age'in d:f,source=d['max-age'],'max-age'
 elif ex is not None:f,source=max(0,ex),'Expires − Date'
 else:f,source=None,'未显式指定'
 fresh=None if f is None else f>actual;unknown=['foo']if 'foo'in d else []
 if 'no-store'in d:status='禁止存储'
 elif shared and 'private'in d:status='共享缓存禁止存储'
 elif unknown:status='含未建模指令，结论不确定'
 elif 'no-cache'in d:status='存储后须验证'
 elif f is None:status='未提供可用的显式新鲜期'
 elif fresh:status='新鲜（可考虑复用）'
 else:status='过期，必须验证'if 'must-revalidate'in d or shared and ('proxy-revalidate'in d or 's-maxage'in d)else'过期，通常验证'
 cases.append(['\n'.join(h),P]);expected.append(dict(age=actual,correctedAge=age+delay,initial=max(app,age+delay),freshness=f,source=source,fresh=fresh,status=status,unknown=unknown))
bad=['Age: -1','Age: 2147483648','Age: 1\nAge: 2','Cache-Control: max-age','Cache-Control: private="foo"','Cache-Control: max-age=1,max-age=2','Date: Wed, 31 Dec 2026 00:00:00 GMT','Other: x']
cases.extend([[x,dict(shared=True,apparent=0,delay=0,resident=0)]for x in bad])
js="""const M=require('./model');let d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(d.map(([s,p])=>{try{return M.calc(s,p)}catch(e){return null}})))"""
o=json.loads(subprocess.run(['node','-e',js],input=json.dumps(cases),text=True,check=True,capture_output=True).stdout)
for r,e in zip(o,expected):assert r==e,(r,e)
assert o[len(expected):]==[None]*len(bad)
print(len(expected),'random HTTP cache-age/preference combinations independently reproduced and 8 restricted invalid cases rejected')

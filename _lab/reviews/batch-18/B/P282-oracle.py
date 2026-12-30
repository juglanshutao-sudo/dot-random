import datetime as dt,random,json,subprocess
rng=random.Random(282);cases=[];expected=[]
for i in range(250):
 y=rng.randrange(1,10000);m=rng.randrange(1,13);d=rng.randrange(1,28);h=rng.randrange(24);mi=rng.randrange(60);sec=rng.randrange(60)
 frac=''.join(str(rng.randrange(10)) for _ in range(rng.randrange(10)))
 off=rng.randrange(-1439,1440)
 local=dt.datetime(y,m,d,h,mi,sec)
 try:u=local-dt.timedelta(minutes=off)
 except OverflowError:continue
 offstr=('+' if off>=0 else '-')+f'{abs(off)//60:02d}:{abs(off)%60:02d}'
 s=local.isoformat(timespec='seconds')+('.'+frac if frac else '')+(offstr if off or i%2 else 'Z')
 delta=u-dt.datetime(1970,1,1);ns=(delta.days*86400+delta.seconds)*10**9+int(frac.ljust(9,'0') or 0)
 cases.append(s);expected.append(dict(utc=u.isoformat(timespec='seconds')+('.'+frac if frac else '')+'Z',ns=str(ns),offset=off,fractionDigits=len(frac)))
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(M.parse)))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
assert out==expected
bad=['0000-01-01T00:00:00Z','2024-02-30T00:00:00Z','1900-02-29T00:00:00Z','2024-01-01T24:00:00Z','2024-01-01T00:00:60Z','2024-01-01T00:00:00-00:00','0001-01-01T00:00:00+01:00','9999-12-31T23:59:59-01:00','2024-01-01T00:00:00.1234567890Z','2024-01-01T00:00:00+24:00']
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>{try{M.parse(x);return false}catch{return true}})))"
assert all(json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(bad).encode())))
print('PASS',len(cases),'independent Gregorian UTC and exact signed nanoseconds 0–9 digits, 10 boundary rejects')

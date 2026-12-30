import datetime as dt,random,json,subprocess
rng=random.Random(220);ds=[]
for year in [1900,1901,1999,2000,2004,2009,2015,2020,2021,2026,2099,2100,2400,9997,9998]:
 for delta in range(-5,8):
  d=dt.date(year,1,1)+dt.timedelta(days=delta)
  if 1900<=d.year<=9998 and 1900<=d.isocalendar().year<=9998:ds.append(d)
for _ in range(180):
 y=rng.randrange(1900,9999)
 d=dt.date(y,1,1)+dt.timedelta(days=rng.randrange(365))
 if 1900<=d.isocalendar().year<=9998:ds.append(d)
expected=[]
for d in ds:
 y,w,day=d.isocalendar()
 start=d-dt.timedelta(days=day-1);end=start+dt.timedelta(days=6)
 expected.append(dict(date=d.isoformat(),iso=f'{y:04d}-W{w:02d}-{day}',y=y,week=w,day=day,first=start.isoformat(),last=end.isoformat(),weeks=dt.date(y,12,28).isocalendar().week))
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>[M.forward(x.date),M.back(x.iso)])))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(expected).encode()))
assert out==[[x,x] for x in expected]
print('PASS',len(ds),'independent Python ISO dates and week inverse / week start/end/number, year bounds')

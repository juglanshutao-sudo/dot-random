import datetime as dt,zoneinfo,json,random,subprocess
zones=['UTC','America/New_York','Europe/Berlin','Asia/Tokyo','Asia/Kolkata','Australia/Lord_Howe','Pacific/Auckland']
cases=[];rng=random.Random(233)
for z in zones:
 for _ in range(10):
  d=dt.datetime(2001+rng.randrange(24),rng.randrange(1,13),rng.randrange(1,28),rng.randrange(24),rng.randrange(60))
  cases.append([d.isoformat(timespec='minutes'),z])
for z,ds in {
 'America/New_York':['2024-03-10T02:30','2024-11-03T01:30','2024-03-10T03:00','2024-11-03T02:00'],
 'Europe/Berlin':['2024-03-31T02:59','2024-10-27T02:30'],
 'Australia/Lord_Howe':['2024-10-06T02:15','2024-04-07T01:45'],
 'Pacific/Auckland':['2024-09-29T02:30','2024-04-07T02:30']}.items():
 cases.extend([d,z] for d in ds)
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>M.find(...x))))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for (s,z),r in zip(cases,out):
 wall=dt.datetime.fromisoformat(s);tz=zoneinfo.ZoneInfo(z);c={}
 for fold in (0,1):
  local=wall.replace(tzinfo=tz,fold=fold);u=local.astimezone(dt.timezone.utc)
  if u.astimezone(tz).replace(tzinfo=None)!=wall:continue
  off=int(local.utcoffset().total_seconds()/60)
  c[u]=off
 expected=[dict(utc=u.isoformat(timespec='minutes').replace('+00:00','Z'),offset=c[u]) for u in sorted(c)]
 assert r['candidates']==expected,(s,z,r,expected)
print('PASS 80 historical and DST gap/fold cases independent Python zoneinfo roundtrip, incl half-hour transitions')

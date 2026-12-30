import datetime as dt,calendar,random,json,subprocess
rng=random.Random(47);D=dt.date
dates=[D(1,1,1),D(9999,12,31),D(1900,2,28),D(2000,2,29),D(2100,3,1),D(4,2,29),D(400,2,29),D(1600,2,29),D(2024,2,29)]+[D.fromordinal(rng.randrange(1,D.max.toordinal()+1))for _ in range(250)]
cases=[(a,b)for a,b in zip(dates,dates[::-1])]+[(a,a)for a in dates[:9]]
shift=[(a,max(1-a.toordinal(),min(D.max.toordinal()-a.toordinal(),rng.randrange(-100000,100000))))for a in dates]
js="""const M=require('./model');let [c,s]=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify([c.map(([a,b])=>M.span(a,b)),s.map(([a,n])=>M.shift(a,n))]))"""
o,p=json.loads(subprocess.run(['node','-e',js],input=json.dumps([[(a.isoformat(),b.isoformat())for a,b in cases],[(a.isoformat(),n)for a,n in shift]]),text=True,check=True,capture_output=True).stdout)
def fmt(a):return dict(y=a.year,m=a.month,d=a.day,ordinal=a.toordinal(),day=a.timetuple().tm_yday,weekday=a.isoweekday(),leap=calendar.isleap(a.year),iso=a.isoformat())
for (a,b),r in zip(cases,o):
 lo,hi=sorted((a,b));s=(b-a).days;ab=abs(s)
 leaps=sum(lo<=D(y,2,29)<=hi for y in range(lo.year,hi.year+1)if calendar.isleap(y))
 assert r==dict(start=fmt(a),end=fmt(b),signed=s,halfOpen=ab,closed=ab+1,open=max(0,ab-1),leapDays=leaps,lo=lo.toordinal(),hi=hi.toordinal())
assert p==[(a+dt.timedelta(days=n)).isoformat() for a,n in shift]
print(len(cases),'date spans incl proleptic year boundaries, weekday/day-of-year/closed leap counts and',len(shift),'valid shifts matched Python datetime/calendar')

import datetime as dt,random,json,subprocess
rng=random.Random(44)
cases=[]
def add(expr,anchor,count,match):
    start=dt.datetime.fromisoformat(anchor);end=start+dt.timedelta(days=2922)
    # independent minute enumeration for dense cases; sparse enumerate hours/mins based on explicit known predicate
    next=[];t=start+dt.timedelta(minutes=1)
    while t<=end and len(next)<count:
        if match(t): next.append(t.isoformat(timespec='minutes')+'Z')
        t+=dt.timedelta(minutes=1)
    cases.append(([expr,anchor,count],next))
for _ in range(40):
    a=rng.randrange(1,16);h=rng.randrange(24);w=rng.randrange(7);d=rng.randrange(1,9)
    step=rng.randrange(1,10)
    expr=f'*/{a} * * * *'
    add(expr,f'2024-02-{d:02d}T{h:02d}:{w:02d}',rng.randrange(1,30),lambda t: t.minute%a==0)
    expr=f'0,15,30,45 {h} {d} * {w}'
    # OR behavior
    add(expr,'2024-02-01T00:00',5,lambda t:t.minute in (0,15,30,45) and t.hour==h and (t.day==d or (t.weekday()+1)%7==w))
add('0 0 * * 7','2024-02-26T00:00',2,lambda t:t.hour==0 and t.minute==0 and t.weekday()==6)
add('0 0 29 2 *','2024-02-28T23:59',1,lambda t:t.hour==0 and t.minute==0 and t.day==29 and t.month==2)
js="const C=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>C.preview(...x).next)))"
actual=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps([x[0] for x in cases]).encode()))
assert actual==[x[1] for x in cases]
print('PASS',len(cases),'independent datetime minute enumeration UTC, OR/day, sunday7, leap day')

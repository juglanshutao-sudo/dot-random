from datetime import datetime as dt,timedelta,timezone
from dateutil.rrule import rrule,WEEKLY,MO,TU,WE,TH,FR,SA,SU
import random,json,subprocess
rng=random.Random(250);codes=['MO','TU','WE','TH','FR','SA','SU'];week=[MO,TU,WE,TH,FR,SA,SU]
fmt=lambda t:t.strftime('%Y%m%dT%H%M%SZ')
cases=[];expect=[]
for i in range(120):
 start=dt(2024+rng.randrange(3),rng.randrange(1,13),rng.randrange(1,28),rng.randrange(24),rng.randrange(60),tzinfo=timezone.utc)
 days=set(rng.sample(range(7),rng.randrange(1,8)));days.add(start.weekday());days=list(days);rng.shuffle(days)
 interval=rng.randrange(1,5);wk=rng.randrange(7);duration=rng.randrange(1,1441)
 count=rng.randrange(1,70) if i%2 else None;until=None if count is not None else start+timedelta(days=rng.randrange(0,730))
 occurrences=list(rrule(WEEKLY,dtstart=start,interval=interval,wkst=week[wk],byweekday=[week[x] for x in days],count=count,until=until))
 excluded=(rng.sample(occurrences,min(len(occurrences),3))+[start+timedelta(seconds=1)])
 cases.append(dict(start=fmt(start),days=','.join(codes[x] for x in days),wkst=codes[wk],interval=interval,minutes=duration,count=count,until=fmt(until) if until else None,except_=None))
 cases[-1].pop('except_');cases[-1]['except']=[fmt(x) for x in excluded]
 expect.append((occurrences,excluded,duration))
js="const M=require('./model');console.log(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')).map(x=>{let r=M.generate(x);return [r,M.ics(r,'abc@dot','20240101T000000Z')]})))"
out=json.loads(subprocess.check_output(['node','-e',js],input=json.dumps(cases).encode()))
for (occ,ex,dur),(r,ics) in zip(expect,out):
 assert r['events']==[dict(start=fmt(x),end=fmt(x+timedelta(minutes=dur))) for x in occ if x not in ex]
 assert r['candidates']==len(occ) and r['skipped']==[fmt(x) for x in occ if x in ex]
 assert r['unmatched']==[fmt(x) for x in ex if x not in occ]
 assert all(len(s.encode())<=75 for s in ics.split('\r\n'))
 unfolded=ics.replace('\r\n ','')
 assert 'RRULE:'+r['rule']+'\r\n' in unfolded and all('EXDATE:'+fmt(x)+'\r\n' in unfolded for x in ex)
print('PASS 120 weekly recurrence dateutil independent COUNT/UNTIL/INTERVAL/WKST/byweekday incl EXDATE and actual ICS unfold')

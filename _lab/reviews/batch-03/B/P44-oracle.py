"""Independent Python datetime/zoneinfo reference, no Intl code."""
import json,subprocess
from datetime import datetime,timedelta,timezone
from zoneinfo import ZoneInfo
cases=[('2026-03-08','A|America/New_York|01:00|04:00\nB|UTC|00:00|23:59',50),('2026-11-01','A|America/New_York|01:00|02:00\nB|UTC|00:00|23:59',120),('2026-03-29','A|Europe/London|00:30|03:15\nB|Asia/Kathmandu|05:45|11:00',90),('2026-10-25','A|Europe/Paris|01:30|03:15\nB|Africa/Johannesburg|01:00|05:15',75),('2026-06-01','A|Asia/Kathmandu|17:00|03:15\nB|Pacific/Chatham|20:30|03:45\nC|America/St_Johns|03:00|21:00',70),('2026-12-31','A|Pacific/Kiritimati|00:30|23:00\nB|Pacific/Honolulu|22:00|09:00',61),('2026-09-15','A|Asia/Tokyo|09:00|09:01\nB|UTC|21:00|23:00',1)]
results=json.loads(subprocess.check_output(['node','-e',"const M=require('./model.js'),fs=require('fs');console.log(JSON.stringify(JSON.parse(fs.readFileSync(0,'utf8')).map(c=>M.calculate(...c))))"],input=json.dumps(cases).encode()))
for (date,raw,dur),r in zip(cases,results):
 base=datetime.fromisoformat(date).replace(tzinfo=timezone.utc);matches=[]
 for i in range(1440):
  good=True
  for row in raw.splitlines():
   _,zone,begin,end=row.split('|');loc=(base+timedelta(minutes=i)).astimezone(ZoneInfo(zone));v=loc.hour*60+loc.minute
   a,b=[int(s[:2])*60+int(s[3:]) for s in [begin,end]]
   good &= (a<=v<b if a<b else v>=a or v<b)
  matches.append(good)
 expected=[];a=None
 for i,v in enumerate(matches+[False]):
  if v and a is None:a=i
  elif not v and a is not None:expected.append((a,i,i-a,i-a>=dur));a=None
 assert [(w['start'],w['end'],w['minutes'],w['fits']) for w in r['windows']]==expected,(date,raw,r['windows'],expected)
 assert r['totalMinutes']==sum(matches)
 print(date,expected)
print('7 cases, 10080 UTC minute combinations incl NY, London, Paris spring/fall, 45/30-minute zones, midnight/international date line; independent ZoneInfo oracle passed')

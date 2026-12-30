import datetime as dt, random, json, subprocess, itertools
rng=random.Random(23)
UTC=dt.timezone.utc;base=dt.datetime(2026,12,30,tzinfo=UTC);ms=lambda x:int(x.timestamp()*1000)
sets=[];expected=[]
for trial in range(60):
 events=[];lines=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//Review//EN']
 for i in range(rng.randrange(1,20)):
  day=rng.randrange(5);all_day=rng.choice([False,True]);kind='DATE' if all_day else 'UTC';start=base+dt.timedelta(days=day,minutes=0 if all_day else rng.randrange(120))
  explicit=rng.choice([False,True]);end=start+dt.timedelta(days=rng.randrange(1,3) if all_day and explicit else (1 if all_day else 0),minutes=rng.randrange(1,120) if not all_day and explicit else 0)
  uid=f'{i:03}';fmt='%Y%m%d' if all_day else '%Y%m%dT%H%M%SZ'
  tag=';VALUE=DATE' if all_day else ''
  lines.extend(['BEGIN:VEVENT','UID:'+uid,'DTSTAMP:20261230T000000Z','DTSTART'+tag+':'+start.strftime(fmt)])
  if explicit:lines.append('DTEND'+tag+':'+end.strftime(fmt))
  lines.extend([r'SUMMARY:A\\x\,B\;C\nD','END:VEVENT'])
  events.append(dict(uid=uid,summary='A\\x,B;C\nD',start=ms(start),end=ms(end),kind=kind))
 lines.append('END:VCALENDAR');sets.append('\r\n'.join(lines))
 events.sort(key=lambda a:(a['start'],a['uid']))
 overlaps=[[a['uid'],b['uid']]for a,b in itertools.combinations(events,2)if a['kind']==b['kind'] and max(a['start'],b['start'])<min(a['end'],b['end'])]
 expected.append(dict(events=events,overlaps=overlaps))
bad=['SUMMARY:bad\\x','SUMMARY:bad\\','RRULE:FREQ=DAILY','DTSTART;TZID=Asia/Shanghai:20261230T000000','DTSTART:20260230T000000Z','DTEND:20261229T000000Z','UID:duplicate']
prefix=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:x','BEGIN:VEVENT','UID:1','DTSTAMP:20261230T000000Z','DTSTART:20261230T010000Z']
suffix=['END:VEVENT','END:VCALENDAR']
bad=['\n'.join(prefix+[x]+suffix)for x in bad]
js="""const M=require('./model');const s=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify(s.map(x=>{try{return M.parse(x)}catch{return null}})))"""
results=json.loads(subprocess.run(['node','-e',js],input=json.dumps(sets+bad),text=True,capture_output=True,check=True).stdout)
for a,b in zip(results,expected):assert a==b,(a,b)
assert results[len(sets):]==[None]*len(bad)
print(len(sets),'random calendars via Python datetime and interval intersections; legal escaped backslash followed by x; all',len(bad),'invalid rejected')

import gzip,json,hashlib,pathlib,collections
r=pathlib.Path(__file__).parent/'evidence';raw=gzip.decompress((r/'raw.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(r/'raw.sha256').read_text().strip();j=json.loads(raw);groups=collections.defaultdict(list);pairs={}
for c in j['cases']:
 a=c['record'];row=c['row'];d=a['dpr'];assert len(row)==64*d and a['left']==10+a['x'] and a['width']==a['w'];assert row[0]==row[-1]==[255]*3;non=[i for i,z in enumerate(row) if z!=[255]*3];assert non and abs(min(non)-d*a['left'])<=2 and abs(max(non)+1-d*(a["left"]+a["width"]))<=2
 mixed=sum(z not in ([255]*3,[0]*3,[192,48,64]) for z in row);groups[d,a['method'],a['x']==0].append(mixed);k=(c['viewport'],d,a['x'],a['w'],a['border']);pairs.setdefault(k,{})[a['method']]=row
print(j['browser'],len(j['cases']),'native cases independent geometry/edge bounds PASS; differing left/translate rows',sum(v['left']!=v['translate'] for v in pairs.values()),'/',len(pairs))
for k,v in sorted(groups.items()):print(k,'mixed pixels',sum(v),'/',len(v),'rows')

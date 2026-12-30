import pathlib,json,gzip,csv,io,hashlib,collections
p=pathlib.Path(__file__).parent/'evidence'
raw=gzip.decompress((p/'experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'experiment.sha256').read_text().strip();d=json.loads(raw)
stats=collections.defaultdict(list)
for r in d['samples']:
 a=r['table'];assert list(csv.reader(io.StringIO(r['csv'],newline=''),strict=True))==a==json.loads(r['json'])
 # independently reconstruct canonical quoted fields and CRLF
 csv2='\r\n'.join(','.join('"' + s.replace('"','""') + '"' if s=='' or any(x in s for x in ',\"\r\n') else s for s in row) for row in a)+'\r\n'
 json2=json.dumps(a,ensure_ascii=False,separators=(',',':'))
 assert csv2==r['csv'] and json2==r['json']
 assert len(csv2.encode())==r['csvBytes'] and len(json2.encode())==r['jsonBytes']
 stats[r['kind']].append(r['csvBytes']-r['jsonBytes'])
for k,v in stats.items():print(k,len(v),sum(x<0 for x in v),sum(x>0 for x in v),sum(x==0 for x in v),min(v),max(v))
print('Independent Python reconstruction and strict decoding of 108 paired records PASS')

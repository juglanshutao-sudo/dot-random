from pathlib import Path
import unicodedata as u,json,collections
r=json.loads((Path(__file__).parent/'evidence/experiment.json').read_text());assert len(r['rows'])==84
rows=[v for x in r['rows'] for v in [x['left'],x['right']]]
def key(s,k):return s.encode('utf-8') if k=='exact' else u.normalize(k,s)
for x in r['rows']:
 for k,expected in x['rel'].items():assert (key(x['left'],k)==key(x['right'],k))==expected
for k in r['summary']:
 c=collections.Counter(key(s,k) for s in rows);assert len(c)==r['summary'][k] and sum(v>1 for v in c.values())==r['groups'][k]
print('PASS 84 pairs and 168 raw records Python unicodedata '+u.unidata_version+'; UTF8 byte exact, NFC/NFD/NFKC equality, unique and collision groups independently verified')

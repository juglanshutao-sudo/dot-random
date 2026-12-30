import gzip,json,itertools,pathlib,hashlib
p=pathlib.Path(__file__).parent/'evidence'
raw=gzip.decompress((p/'experiment.json.gz').read_bytes())
assert hashlib.sha256(raw).hexdigest()==(p/'experiment.sha256').read_text().strip()
data=json.loads(raw)
for r in data['rows']:
 n=len(r['items']);pair=r['pairs'];order=r['order'];lex=r['lex']
 assert sorted(order)==list(range(n)) and sorted(lex)==list(range(n))
 assert lex==sorted(range(n),key=lambda i:r['items'][i].encode('utf-16-be'))
 eq=inv=0
 for i,j in itertools.combinations(order,2):
  assert pair[i][j]<=0 and pair[i][j]==-pair[j][i]
  if pair[i][j]==0: assert i<j;eq+=1
  inv+=lex.index(i)>lex.index(j)
 assert eq==r['equal'] and inv==r['inversions']
 if r['items'][0]=='file100':
  assert (pair[0][1]>0)==r['numeric']
print('PASS',len(data['rows']),'pair matrix oracle; inversions',min(r['inversions'] for r in data['rows']),max(r['inversions'] for r in data['rows']),'equal',min(r['equal'] for r in data['rows']),max(r['equal'] for r in data['rows']),data['meta'])

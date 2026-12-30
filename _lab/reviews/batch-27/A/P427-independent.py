import json,gzip,hashlib,sys,itertools
from pathlib import Path
p=Path(sys.argv[1]);raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment.sha256').read_text().strip()
D=json.loads(raw);rows=D['rows'];assert len(rows)==288;seen=0
for g in rows:
 a=g['items'];n=len(a);m=g['pairs'];assert all(len(q)==n for q in m)
 assert all(m[i][j]==-m[j][i] and m[i][j] in (-1,0,1) for i in range(n) for j in range(n))
 order=sorted(range(n),key=lambda j:(sum(m[i][j]<0 for i in range(n)),j))
 lex=sorted(range(n),key=lambda j:a[j].encode('utf-16-be'))
 rank={v:k for k,v in enumerate(lex)};assert g['order']==order and g['lex']==lex
 assert all(m[i][j]<=0 for i,j in itertools.combinations(order,2))
 assert g['inversions']==sum(rank[i]>rank[j] for i,j in itertools.combinations(order,2))
 assert g['equal']==sum(m[i][j]==0 for i,j in itertools.combinations(order,2))
 assert g['options']['locale']==g['loc'] and g['options']['numeric']==g['numeric'] and g['options']['sensitivity']==g['sensitivity']
 seen+=n*n
print('PASS',len(rows),'archived groups',seen,'raw matrix entries; stable rank via predecessor counts, UTF16 bytes and inversion/equality; browser version',D['meta'])

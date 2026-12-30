import pathlib,json,math
z=json.loads((pathlib.Path(__file__).parent/'evidence/geometry.json').read_text());assert len(z['cases'])==48
maxerr=0;straight=0;curved=0
for x in z['cases']:
 r=x['actual'];assert len(r['chars'])==4
 est=float(r['off'][:-1])*r['len']/100 if r['off'].endswith('%') else float(r['off']);assert abs(est-r['d'])<1e-5
 if r['shape']=='line':
  straight+=1;assert r['len']==280
  direction=-1 if r['reverse'] else 1;start=300 if r['reverse'] else 20
  for a in r['chars']:
   for k,t in [('start',a['plainStart']),('end',a['plainEnd'])]:
    e=[start+direction*(est+t),70];maxerr=max(maxerr,*[abs(v-w) for v,w in zip(a[k],e)])
 else:
  curved+=1
  for a in r['chars']:assert all(math.isfinite(v) for v in a['start']+a['end']+[a['rotation']])
assert maxerr<.15
print(z['browser'],straight,'straight states, max start/end positional diff',maxerr,'px;',curved,'finite native curved observed states PASS')

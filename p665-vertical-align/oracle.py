import pathlib,json
z=json.loads((pathlib.Path(__file__).parent/'evidence/geometry.json').read_text());assert len(z['cases'])==180
errs=[];rows={}
for c in z['cases']:
 r=c['actual'];chosen=r['inner'] if r['mode']=='text' else r['bottom'];assert r['chosen']==chosen and r['bottom']-r['top']==r['h'];a=r['align']
 e=abs(r['top']) if a=='top' else abs(r['bottom']-r['lineHeight']) if a=='bottom' else abs(r['base']-chosen-{'baseline':0,'8px':8,'-8px':-8}[a]);errs.append(e);assert e<.04
 rows.setdefault(r['mode'],[]).append(r['lineHeight'])
print(z['browser'],'180 actual inline alignment states max geometric error',max(errs),'actual line heights',{k:(min(v),max(v)) for k,v in rows.items()},'PASS')

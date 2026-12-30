import pathlib,json,re,collections
d=json.loads((pathlib.Path(__file__).parent/'evidence/experiment.json').read_text())
def u16(s):return len(s.encode('utf-16-le'))//2
def offsets(parts):return [u16(''.join(parts[:i])) for i in range(1,len(parts))]
stats=collections.defaultdict(lambda:[0,0,0])
assert len(d['samples'])==24
for r in d['samples']:
 t=offsets(r['labels']);assert r['expected']==t and ''.join(r['labels'])==r['text']
 n=offsets(r['nativeParts']);g=[u16(r['text'][:m.end()]) for m in re.finditer(r'[.!?。！？…]+[ \t\r\n]*',r['text']) if m.end()<len(r['text'])]
 assert r['native']==n and r['regex']==g and ''.join(r['nativeParts'])==''.join(r['regexParts'])==r['text']
 for method,p in [('native',n),('regex',g)]:
  tp=len(set(t)&set(p));fp=len(set(p)-set(t));fn=len(set(t)-set(p));m=r[method+'Score'];assert (m['tp'],m['fp'],m['fn'])==(tp,fp,fn)
  assert m['precision']==(tp/(tp+fp) if tp+fp else None) and m['recall']==(tp/(tp+fn) if tp+fn else None) and m['f1']==(2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else None)
  for k in [(r['locale'],method),('ALL',method)]:
   for i,x in enumerate([tp,fp,fn]):stats[k][i]+=x
print(d['browser'])
for k,(tp,fp,fn) in stats.items():print(*k,tp,fp,fn,'P',round(tp/(tp+fp),4) if tp+fp else None,'R',round(tp/(tp+fn),4) if tp+fn else None,'F1',round(2*tp/(2*tp+fp+fn),4) if 2*tp+fp+fn else None)
print('Independent corpus labels, regex UTF16, native transcript reconstruction, counts and F1 PASS')

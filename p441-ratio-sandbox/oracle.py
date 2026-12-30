import pathlib,json
d=json.loads((pathlib.Path(__file__).parent/'evidence/layout.json').read_text())
assert len(d['cases'])==64
explicit=0;intrinsic=0
for c in d['cases']:
 w,h,q,_,mw,_,mh=c['inputs'];r=c['results']
 if w!='auto' and h!='auto':
  for x in r:assert abs(x['w']-min(int(w),int(mw)))<.02 and abs(x['h']-min(int(h),int(mh)))<.02
  explicit+=1
 if w=='240' and h=='auto' and q.startswith('auto') and mw=='500' and mh=='500':
  assert abs(r[1]['h']-135)<.02;intrinsic+=1
print('Exact clamp of both definite sizes:',explicit,'fixed cases; natural image transfer:',intrinsic,'unclamped cases PASS')

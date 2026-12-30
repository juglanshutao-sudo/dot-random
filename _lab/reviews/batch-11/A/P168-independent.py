import sys,json,subprocess,cmath,math,itertools,xml.etree.ElementTree as ET
from pathlib import Path
import numpy as np
p=Path(sys.argv[1]);js="const m=require(process.argv[1]);console.log(JSON.stringify(m.presets))"
presets=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())]))
cases=[dict(x,iter=i) for x in presets for i in range(min(x['iter']+1,5))]
cases.extend(dict(axiom='F[+F]f[-F]F',rules='',iter=0,angle=a,step=s,width=1,palette=0) for a,s in itertools.product([0,45,90,180],[1,20]))
cases.extend([dict(axiom='X',rules='X=',iter=8,angle=0,step=1,width=1,palette=0),dict(axiom='F',rules='F=FF',iter=8,angle=90,step=2,width=.5,palette=2),dict(axiom='[F]F',rules='',iter=0,angle=90,step=1,width=5,palette=1)])
js="const m=require(process.argv[1]);let a=JSON.parse(require('fs').readFileSync(0));console.log(JSON.stringify(a.map(x=>{let d=m.build(x);return {d,svg:m.svg(d)}})))"
out=json.loads(subprocess.check_output(['node','-e',js,str((p/'core.js').resolve())],input=json.dumps(cases).encode()))
worst=0
for case,z in zip(cases,out):
 rules=dict(line.split('=',1) for line in case['rules'].splitlines() if line);word=case['axiom']
 for i in range(case['iter']):word=word.translate(str.maketrans(rules))
 d=z['d'];assert d['word']==word and d['wordLength']==len(word)
 pos=0j;heading=-1j;turn=cmath.exp(1j*math.radians(case['angle']));stack=[];segments=[];mx=0
 for c in word:
  if c in ('F','f'):
   end=pos+case['step']*heading
   if c=='F':segments.append((pos.real,pos.imag,end.real,end.imag,len(stack)))
   pos=end
  elif c=='+':heading*=turn
  elif c=='-':heading/=turn
  elif c=='[':stack.append((pos,heading));mx=max(mx,len(stack))
  elif c==']':pos,heading=stack.pop()
 assert len(segments)==len(d['segments']) and mx==d['maxDepth']
 for a,b in zip(segments,d['segments']):
  v=[b[k] for k in ['x1','y1','x2','y2','depth']];diff=max(abs(x-y) for x,y in zip(a,v));worst=max(worst,diff);assert diff<1e-9
 xs=[0]+[q for s in segments for q in [s[0],s[2]]];ys=[0]+[q for s in segments for q in [s[1],s[3]]]
 assert np.allclose(d['bounds'],[min(xs),min(ys),max(xs),max(ys)],atol=1e-9)
 tree=ET.fromstring(z['svg']);ns='{http://www.w3.org/2000/svg}';paths=tree.findall(ns+'path');assert len(paths)==len(segments)
print(len(cases),'grammar/angle/iteration configs; independent simultaneous translate, complex turtle stack, segment geometry/depth/bounds, SVG paths; max error',worst)

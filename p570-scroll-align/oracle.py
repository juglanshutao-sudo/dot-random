import pathlib,json
z=json.loads((pathlib.Path(__file__).parent/'evidence/geometry.json').read_text());assert len(z['cases'])==648
mism=[]
for r in z['cases']:
 a=r['actual'];t=(a['i']-1)*40;p=a['p'];m=a['m'];ini=a['init'];block=a['block'];lo=t-p-m;hi=t+40+p+m-160
 target={'start':lo,'center':t-60,'end':hi,'nearest':min(lo,max(hi,ini))}[block];pred=max(0,min(240,target));assert pred==r['reference'] and a['before']==ini and a['top']==t-a['after'] and a['bottom']==t-a['after']+40 and a['max']==240 and a['windowDelta']==0 and 0<=a['after']<=240
 if a['after']!=pred:
  assert block=='nearest' and a['after']==ini and a['top']>=p and a['bottom']<=160-p and a['top']-m<p
  mism.append((r['viewport'],a['i'],p,m,ini,pred,a['after']))
assert len(mism)==4
print(z['browser'],'648 actual states, simple expanded-box reference matches',648-len(mism),'observed nearest exceptions',mism,'PASS')

import json,math
def ref(m,v):
 try:mx=float(m);mx=mx if mx>0 and math.isfinite(mx)else 1.
 except (ValueError,TypeError):mx=1.
 try:vl=float(v);vl=min(mx,max(0,vl)) if math.isfinite(vl)else 0.
 except (ValueError,TypeError):vl=0.
 return mx,vl,(-1. if v is None else vl/mx),v is None
def check(r):
 mx,v,pos,ind=ref(r['rawMax'],r['rawValue'])
 assert [r['max'],r['value'],r['position'],r['indeterminate']]==[mx,v,pos,ind]and r['labelCount']==1
if __name__=='__main__':
 r=json.load(open('evidence/states.json'))
 for q in r['cases']:check(q['actual'])
 for q in r['ax']:
  assert q['role']['value']=='progressbar' and q['name']['value']=='实验进度';check(q['actual'])
 print('PASS',len(r['cases']),'archived actual progress attributes/DOM sanitizer/indeterminate;',len(r['ax']),'AX role/name records')

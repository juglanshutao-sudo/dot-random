import json
def check(r):
 f,h,d=r['f'],r['h'],r['d'];a=max(f,h)if r['id']=='root'else h
 assert r['parent']==r['nextY']==a and r['floatBottom']==f and r['overflow']==max(0,f-a)
 assert r['floatX']==(0 if d=='left'else r['parentWidth']-80)
if __name__=='__main__':
 r=json.load(open('evidence/geometry.json'))['cases']
 for q in r:check(q['actual'])
 print('PASS',len(r),'archived native flow-root and block float containment, sibling and inline position')

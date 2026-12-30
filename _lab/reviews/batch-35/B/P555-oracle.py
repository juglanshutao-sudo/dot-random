import json
r=json.load(open('evidence/geometry.json'))['cases']
def check(a):
 e=[a['pw'],a['ph']]if a['cont']else[a['w'],a['h']]
 assert a['item']==e and a['child']==[a['w'],a['h']]
 assert a['outer']==(e if a['layout']=='block'else [e[0]+58,max(e[1],30)])
 assert a['computed']==('size' if a['cont']else'none')
 assert a['sibling']==([0,0] if a['layout']=='block'else[50,30])
if __name__=='__main__':
 for q in r:check(q['actual'])
 print('PASS',len(r),'archived native containment geometry including uncontained child and actual sibling size')

import json
r=json.load(open('evidence/geometry.json'))['cases']
def check(a,n,ref):
 m=a['mode'];g=ref*(2 if m=='stable both-edges'else (0 if m=='auto'and n==2 else 1))
 assert a['gutter']==g and a['client']==a['outer']-g and a['content']==a['client']
 assert a['left']==(ref if m=='stable both-edges'else 0)
 assert (a['scrollHeight']>a['clientHeight'])==(n==12)
 assert a['css']==m
if __name__=='__main__':
 for q in r:check(q['actual'],q['n'],q['reference'])
 print('PASS',len(r),'archived native geometry relative to measured auto thickness, left/both gutter and overflow')

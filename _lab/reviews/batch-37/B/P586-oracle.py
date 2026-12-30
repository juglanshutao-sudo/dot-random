import json,numpy as np
def check(q):
 L=q['len'];orig=q['actual'][0];n=orig['span'];t=q['t'];assert len(orig['chars'])==len(t)
 for a in q['actual'][1:]:
  assert abs(a['span']-L)<.16
  for i,(u,v)in enumerate(zip(orig['chars'],a['chars'])):
   for k in ['a','b']:
    x=u[k][0]-90;pred=90+x+(L-n)*i/(len(t)-1)if a['id']=='spacing'else 90+x*L/n
    assert abs(v[k][0]-pred)<.16
if __name__=='__main__':
 r=json.load(open('evidence/geometry.json'))['cases']
 for q in r:check(q)
 print('PASS',len(r),'archived native SVG textLength triplets; independent character advance/distributed spacing vs glyph scaling')

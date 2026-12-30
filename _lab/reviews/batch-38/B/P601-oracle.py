import json
def check(r):
 w=r['w'];space=140-w;x=0 if r['mode']=='safe'and space<0 else space/(2 if r['a']=='center'else 1)
 assert r['x']==x and r['width']==w and r['startClip']==max(0,-x)and r['endClip']==max(0,x+w-140)
 assert r['css']==r['mode']+' '+r['a']
if __name__=='__main__':
 r=json.load(open('evidence/geometry.json'))['cases']
 for q in r:check(q['actual'])
 print('PASS',len(r),'archived native safe/unsafe alignments; independent available-space positioning and clip geometry')

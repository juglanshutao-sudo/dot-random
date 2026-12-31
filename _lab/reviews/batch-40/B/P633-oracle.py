import json
def ref(r):
 d=[r['w'],r['h']];p=r['p'];b=r['b'];content=[max(0,x-2*(p+b)) for x in d] if r['mode']=='border-box' else d
 outer=[x+2*(p+b) for x in content];return dict(content=content,outer=outer,offset=outer,client=[x+2*p for x in content])
def check(r):
 assert all(r[k]==v for k,v in ref(r).items()),r
if __name__=='__main__':
 cases=json.load(open('evidence/geometry.json'))['cases'];assert len(cases)==144
 for c in cases:check(c['actual'])
 print('PASS 144 archived native geometry records, independent content clamp and box sums')

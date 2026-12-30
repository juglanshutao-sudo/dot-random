from common import *
def ref(a):
 i=[a['pw'],a['ph']] if a['cont'] else [a['w'],a['h']]
 sib=[50,30] if a['layout']=='grid' else [0,0]
 o=[i[0]+58,max(i[1],30)] if a['layout']=='grid' else i
 return i,o,[a['w'],a['h']],sib
if __name__=='__main__':
 p=Path(sys.argv[1]).resolve();assert sha(p)=='ff9e820b77fdd0cf64e2e11c7d975ba51f458bc2fa949aa3f98edaca4de6abf8'
 data=json.loads((p/'evidence/geometry.json').read_text());raw=data['cases'];assert len(raw)==72
 keys=set()
 for d in raw:
  a=d['actual'];assert ref(a)==(a['item'],a['outer'],a['child'],a['sibling'])
  assert a['computed']==('size' if a['cont'] else 'none');keys.add((d['viewport'],a['layout'],a['w'],a['h'],a['pw'],a['ph'],a['cont']))
 assert len(keys)==72
 print('PASS 72 archived native cases',data['browser'],'direct geometry invariant, all expected combinations')

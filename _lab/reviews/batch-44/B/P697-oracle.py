import json
def check(r):
 h=r['h'];i=r['item'];p=r['pct']
 H=3*i if h=='auto'else int(h)
 for mode,a in r['out'].items():
  # Intrinsic cyclic percentages excluded in sizing; grid resolves post-size, auto flex zero.
  G=0 if h=='auto'and mode=='flex'else H*p/100
  assert abs(a['height']-H)<.04 and all(abs(x-G)<.04 for x in a['gaps']) and abs(a['end']-(3*i+2*G))<.08,(r,mode)
if __name__=='__main__':
 rs=json.load(open('evidence/geometry.json'))['cases'];assert len(rs)==54
 for r in rs:check(r['actual'])
 print('PASS 108 archive actual grid/flex geometry states, independent cyclic percentage size/used gap rule and last-item end positions')

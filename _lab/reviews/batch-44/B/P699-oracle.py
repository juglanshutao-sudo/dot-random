import json,collections
def check(a,fonts):
 for k,v in a['measure'].items():
  assert v['css']==k and abs(v['width']-v['range'])<.04 and v['width']>0 and fonts[k]
 n=a['measure']['none']['width'];assert abs(a['delta']-(a['measure']['normal']['width']-n))<1e-12 and abs(a['autoDelta']-(a['measure']['auto']['width']-n))<1e-12
if __name__=='__main__':
 rs=json.load(open('evidence/raw.json'))['cases'];assert len(rs)==216;count=collections.Counter()
 for r in rs:
  a=r['actual'];check(a,r['fonts']);stand=a['font'],a['size'],a['text'];count[(a['font'],a['size'],a['delta']!=0)]+=1
 print('PASS 216 archived native kerning DOM/Range measurements, actual CDP font records, independent delta arithmetic; observed finite samples',dict(count))

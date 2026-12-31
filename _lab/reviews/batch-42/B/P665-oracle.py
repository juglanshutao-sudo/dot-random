import json
def check(r):
 assert r['bottom']-r['top']==r['h'] and r['align']==r['css']
 if r['mode']=='text':assert r['inner'] is not None;chosen=r['inner']
 else:chosen=r['bottom']
 assert chosen==r['chosen'] and r['shift']==r['base']-chosen
 a=r['align']
 if a=='top':assert abs(r['top'])<.04
 elif a=='bottom':assert abs(r['bottom']-r['lineHeight'])<.04
 else:assert abs(r['base']-chosen-(0 if a=='baseline'else int(a[:-2])))<.04
if __name__=='__main__':
 a=json.load(open('evidence/geometry.json'))['cases'];assert len(a)==180
 for c in a:check(c['actual'])
 print('PASS 180 archived actual inline-block geometry; independent baseline marker rule, fallback bottom edge for empty/hidden and offsets/top/bottom align')

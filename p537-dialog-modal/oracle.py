import pathlib,json
z=json.loads((pathlib.Path(__file__).parent/'evidence/dialog.json').read_text());cases=z['cases'];expect=[('background closed','closed','outside',1),('showModal autofocus','modal','field',1),('modal Tab','modal','probe',1),('modal second Tab','modal','close',1),('modal Shift+Tab','modal','probe',1),('modal probe denied','modal','probe',1),('Esc closes modal','closed','modal',1),('show autofocus','nonmodal','field',1),('nonmodal probe succeeds','nonmodal','outside',1),('nonmodal background click','nonmodal','outside',2),('close nonmodal','closed',None,2),('explicit modal close','closed','modal',2)]
assert len(cases)==2*len(expect)
for w in [1440,320]:
 rows=[x for x in cases if x['viewport']==w];assert len(rows)==len(expect)
 for x,(step,mode,active,count) in zip(rows,expect):
  n=x['native'];assert x['step']==step and n['mode']==mode and n['count']==count and (active is None or n['active']==active) and len(x['logs'])<=16
  if step=='Esc closes modal':assert any(e['kind']=='cancel' for e in x['logs'])
print(z['browser'],len(cases),'native focus and modal states, expected event/return focus PASS')

from pathlib import Path
import json,urllib.parse,xml.etree.ElementTree as ET,math
R=json.loads(Path('evidence/choices.json').read_text())['cases'];assert len(R)==40
for z in R:
 w=z['viewport'];d=z['dpr'];key=z['key'];slot={'fixed160':160,'fixed220':220,'half':w/2,'full':w,'media':220 if w<=500 else 440}[key]
 t=slot*d;i=next((v for v in [160,320,640,960]if v>=t),960)
 assert z['ref']==dict(slot=slot,target=t,ideal=i)
 src=z['currentSrc']
 if src.startswith('data:'):data=urllib.parse.unquote(src.split(',',1)[1])
 else:
  assert src==f"assets/candidate-{z['chosen']}.svg"
  data=Path(src).read_text()
 xml=ET.fromstring(data)
 assert int(xml.get('width'))==z['chosen'] and int(xml.get('height'))==z['chosen']*5/8 and z['chosen'] in [160,320,640,960]
 assert 0<z['actualWidth']<=z['requested'] and abs(z['actualHeight']/z['actualWidth']-.625)<.02
print('PASS 40 archived currentSrc URI exact SVG resource width decoding, actual ratio and independently computed declared slot/target/candidate reference (chosen not assumed forced)')

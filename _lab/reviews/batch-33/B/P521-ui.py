from native import *
import json
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  def run(s,width):
   p.fill('#text',json.dumps(s));p.fill('#width',str(width));assert p.locator('#out').is_hidden();p.click('#run');assert p.locator('#out').is_visible();return p.evaluate('last')
  # Anchors on unambiguous ASCII monospace positions.
  z=run('X    Y',320);rr=z['rows'];g=rr[1]['chars'][0][0]['w']
  for j,r in enumerate(rr):
   assert abs(r['chars'][-1][0]['x']-(2 if j==0 else 5)*g)<.12
  z=run('X\n\nY',320)
  assert [x['metrics']['lines'] for x in z['rows']]==[1,3,3,3]
  z=run('ABCDEFGHIJKLMNOP Q',80)
  assert z['rows'][1]['metrics']['lines']==1 and z['rows'][1]['metrics']['overflow']>0
  assert z['rows'][0]['metrics']['lines']==2
  z=run('X                    ',80)
  assert z['rows'][3]['metrics']['lines']>z['rows'][2]['metrics']['lines']
  z=run('X\tY',320);g=z['rows'][1]['chars'][0][0]['w']
  assert abs(z['rows'][0]['chars'][-1][0]['x']-2*g)<.12
  assert z['rows'][1]['chars'][-1][0]['x']>2*g
  p.fill('#text','"bad\\r"');p.click('#run');assert p.locator('#out').is_hidden()
  done(p,e,req,w,'5 fresh layout anchor inputs (collapse LF, long word, trailing spaces, tab), invalid/stale')

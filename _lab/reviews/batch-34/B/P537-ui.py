from native import *
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  def mode(open,modal):
   p.wait_for_function('a=>{let d=document.querySelector("dialog");return d.open===a[0]&&d.matches(":modal")===a[1]}',arg=[open,modal])
  p.click('#outside');assert p.evaluate('count')==1
  p.click('#modal');mode(True,True);assert p.evaluate('document.activeElement.id')=='field'
  p.click('#probe');assert p.evaluate('document.activeElement.id')!='outside';assert '未获得焦点' in p.locator('#dstatus').inner_text()
  # A modal's true physical focus trap is observed via several Tabs.
  for _ in range(5):p.keyboard.press('Tab');assert p.evaluate('document.activeElement.id')!='outside'
  p.keyboard.press('Escape');mode(False,False)
  p.wait_for_function('document.activeElement.id==="modal"')
  assert p.evaluate("logs.some(x=>x.kind==='cancel')")
  p.click('#nonmodal');mode(True,False);p.click('#probe')
  assert p.evaluate('document.activeElement.id')=='outside' and '成功' in p.locator('#dstatus').inner_text()
  p.click('#outside');assert p.evaluate('count')==2
  p.click('#close');mode(False,False)
  done(p,e,req,w,'actual modal/autofocus/probe denied/Tab/Escape/focus return + nonmodal background and close')

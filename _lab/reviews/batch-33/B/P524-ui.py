from native import *
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  def check(id,vis):
   p.wait_for_function('a=>document.activeElement.id===a[0]&&document.activeElement.matches(":focus-visible")===a[1]',arg=[id,vis])
   p.wait_for_function('a=>document.querySelector("#current").textContent.includes("焦点 "+a[0]) && [...document.querySelectorAll("#states tr")].some(r=>r.cells[0].textContent===a[0]&&r.cells[1].textContent==="是"&&r.cells[2].textContent===(a[1]?"是":"否"))',arg=[id,vis])
   actual=p.evaluate('''()=>[...document.querySelectorAll('#states tr')].map(r=>[...r.cells].map(c=>c.textContent))''')
   for rid,focus,visible,outline in actual:
    z=p.evaluate('''id=>{let x=document.getElementById(id),s=getComputedStyle(x);return[x.matches(':focus'),x.matches(':focus-visible'),s.outlineStyle+' '+s.outlineWidth+' '+s.outlineColor]}''',rid)
    assert z==[focus=='是',visible=='是',outline],(rid,z,actual)
  p.keyboard.press('Tab');check('button',True)
  p.keyboard.press('Tab');check('link',True)
  p.click('#check');check('check',False)
  p.keyboard.press('Shift+Tab');check('text',True)
  p.click('#button');check('button',False)
  p.click('#label');check('text',True)
  p.click('#button');p.keyboard.press('Tab');check('link',True)
  for _ in range(20):p.keyboard.press('Tab')
  assert p.locator('#log tr').count()<=16
  p.click('#clear');p.wait_for_function('document.querySelectorAll("#log tr").length===0')
  done(p,e,req,w,'7 actual mixed native interactions and full DOM rows/styles, bounded log, clear')

from native import *
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for a in [[],[-50,50,-50,0,50],[1]*80,list(range(39,-41,-1))]:
   p.fill('#a',','.join(map(str,a)));p.click('#go')
   ids=[int(s[1:])for s in p.locator('#out small').all_inner_texts()]
   assert ids==sorted(range(len(a)),key=lambda i:a[i])
   assert p.locator('#ref small').all_inner_texts()==p.locator('#out small').all_inner_texts()
   assert p.locator('#steps tbody tr').count()==len(a)
  p.fill('#a','51');p.click('#go');assert p.locator('#err').inner_text()
  done(p,e,req,w,'4 actual empty/duplicate extremes/reverse80 inputs, actual stable ID order and slots/invalid')

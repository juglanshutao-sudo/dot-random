from native import *
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  for t,W,n in [('A fresh long sentence with some words to force line wrapping across the entire example text.',120,2),('这是新文字的多行截断实验，用更长文字查看实际可见行与原文本的区别。',180,1),('OK',220,4)]:
   p.fill('#text',t);p.select_option('#w',str(W));p.select_option('#n',str(n))
   a=p.evaluate('''()=>['full','limited'].map(id=>{let e=document.getElementById(id),r=e.getBoundingClientRect();return{w:r.width,h:r.height,s:e.scrollHeight,t:e.textContent,clamp:getComputedStyle(e).webkitLineClamp}})''')
   assert a[0]['t']==a[1]['t']==t and a[0]['w']==a[1]['w']==W and a[1]['clamp']==str(n)
   assert a[1]['h']==min(24*n,a[0]['h'])
   assert p.locator('#rows tr').count()==2
  p.fill('#text','');assert p.locator('#rows tr').count()==0 and p.locator('#error').inner_text()
  done(p,e,req,w,'3 fresh long English/Chinese and short text actual line-box clamp, native property & full text intact, invalid clear')

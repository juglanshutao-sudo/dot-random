import sys,os,heapq
from pathlib import Path
from playwright.sync_api import sync_playwright
from collections import OrderedDict
p=Path(sys.argv[1])
def generate(n,s):
 v=[]
 for i in range(2*n*n):s=(1664525*s+1013904223)%2**32;v.append(s*11//2**32-5)
 return v[:n*n],v[n*n:]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for width in (320,1440):
  page=b.new_page(viewport={'width':width,'height':900},offline=True);err=[];net=[]
  page.on('pageerror',lambda e:err.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto((p/'index.html').resolve().as_uri())
  def run(n,t,c,s):
   for k,v in [('n',n),('b',t),('cap',c),('seed',s)]:page.locator('#'+k).fill(str(v))
   assert not page.locator('#matrix').inner_text();page.locator('#run').click()
  for n,t,c in [(3,2,4),(24,7,1),(1,48,4096)]:
   run(n,t,c,0);A,B=generate(n,0)
   C=[sum(A[i*n+k]*B[k*n+j] for k in range(n)) for i in range(n) for j in range(n)]
   assert list(map(int,page.locator('#matrix td').all_inner_texts()))==C
   assert '结果完全相同：是'==page.locator('#check').inner_text()
   assert '访问 '+str(4*n**3) in page.locator('#naive').inner_text()
   if c==1 and n>1:assert str(3*n**3)+' 次缺失' in page.locator('#naive').inner_text()
  for k,v in [('seed',''),('n','25'),('cap','0'),('b','0')]:
   page.locator('#'+k).fill(v);page.locator('#run').click();assert not page.locator('#matrix').inner_text();run(3,2,4,0)
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
  assert not err and not net,(err,net)
  page.close();print(width,'actual 24×24 DOM matrix independent product, cap1 access counts, n1/cap4096, invalid clear, no errors/network/overflow')
 b.close()

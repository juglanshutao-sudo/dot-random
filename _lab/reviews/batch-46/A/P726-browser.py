import sys,runpy
from pathlib import Path
def exercise(page,p):
 for size,R,C in [('4x4',4,4),('5x6',5,6)]:
  page.locator('#size').select_option(size);b=[(r+c)%2+1 for r in range(R) for c in range(C)];t=1
  def click(i):page.locator('#p'+str(i)).click()
  assert page.locator('.cell').count()==R*C
  click(0);click(3);assert page.locator('.empty').count()==0;click(0)
  ply=0
  while True:
   m=[(i,j) for i,v in enumerate(b) if v==t for j,w in enumerate(b) if w==3-t and abs(i//C-j//C)+abs(i%C-j%C)==1]
   if not m:break
   i,j=m[0];click(i);assert page.locator('#p'+str(j)).get_attribute('class').find('available')>=0;click(j);b[i]=0;b[j]=t;t=3-t;ply+=1
   assert page.locator('.empty').count()==ply
  assert ('黑方' if 3-t==1 else '白方')+'获胜' in page.locator('#status').inner_text()
  page.locator('#undo').click();assert '获胜' not in page.locator('#status').inner_text() and page.locator('.empty').count()==ply-1
  page.locator('#reset').click();assert page.locator('.empty').count()==0
runpy.run_path(str(Path(__file__).with_name('browser-helper.py')))['run'](Path(sys.argv[1]),exercise)

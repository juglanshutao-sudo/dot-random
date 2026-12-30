from collections import deque
from pathlib import Path
import sys,json,subprocess,os
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]).resolve()
maps=json.loads(subprocess.check_output(['node','-e','console.log(JSON.stringify(require(process.argv[1]).maps))',str(p/'core.js')],text=True))
def bfs(m):
    n=len(m);D=[(-1,0),(0,1),(1,0),(0,-1)]
    start=next((r,c,0) for r in range(n) for c in range(n) if m[r][c]=='S')
    prev={start:None};q=deque([start])
    while q:
        s=q.popleft();i,j,mask=s
        if mask==3 and m[i][j]=='E':
            path=[]
            while prev[s] is not None:
                s,a=prev[s];path.append(a)
            return path[::-1]
        for d,(di,dj) in enumerate(D):
            x,y,ms=i,j,mask
            while 0<=x+di<n and 0<=y+dj<n and m[x+di][y+dj]!='#':
                x+=di;y+=dj
                if m[x][y]=='A':ms|=1
                if m[x][y]=='B':ms|=2
            nxt=(x,y,ms)
            if nxt not in prev:
                prev[nxt]=(s,d);q.append(nxt)
    raise ValueError('unsolvable')
paths=[bfs(m) for m in maps]
print('Independent deque BFS shortest:',[len(x) for x in paths]);assert [len(x) for x in paths]==[5,6,9,11,14,16]
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 pg=b.new_page(viewport={'width':360,'height':800});errs=[];net=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:net.append(r.url) if r.url.startswith(('http://','https://')) else None)
 pg.goto((p/'index.html').as_uri())
 for i,path in enumerate(paths):
  pg.locator('#level').select_option(str(i))
  assert pg.locator('#par').inner_text()==str(len(path))
  for d in path:pg.locator(f'[data-dir="{d}"]').click()
  assert '抵达出口' in pg.locator('#msg').inner_text()
  assert pg.locator('#moves').inner_text()==str(len(path))
  assert pg.locator('#beacons').inner_text()=='2 / 2'
  pg.locator('#undo').click()
  assert pg.locator('#moves').inner_text()==str(len(path)-1)
  pg.locator(f'[data-dir="{path[-1]}"]').click()
  assert '抵达出口' in pg.locator('#msg').inner_text()
  pg.locator('#reset').click();assert pg.locator('#moves').inner_text()=='0' and pg.locator('#beacons').inner_text()=='0 / 2'
 assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
 assert not errs and not net,(errs,net)
 print('360px: independently computed shortest routes manually executed 6/6; undo, repeat solution and reset all; no layout overflow/network/pages errors')
 pg.close();b.close()

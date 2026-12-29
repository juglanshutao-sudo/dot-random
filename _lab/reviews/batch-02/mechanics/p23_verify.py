from pathlib import Path
import json,statistics,hashlib
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[4];p=root/'p23-rectangle-packing'
with sync_playwright() as pl:
 b=pl.chromium.launch(executable_path='/workspace/shared/dot-random-browser/chromium',args=['--no-sandbox'])
 page=b.new_page();page.goto((p/'index.html').as_uri())
 data=page.evaluate("()=>Array.from({length:60},(_,i)=>({seed:i+21,value:compare(i+21,24,'area')}))")
 extra=page.evaluate("()=>[shelf([{id:1,w:241,h:20},{id:2,w:240,h:160}]),guillotine([{id:1,w:241,h:20},{id:2,w:240,h:160}])]")
 b.close()
def generated(seed,n):
 s=seed; ls=[]
 for i in range(1,n+1):
  s=(s*1664525+1013904223)&0xffffffff;w=12+(s*70//2**32)
  s=(s*1664525+1013904223)&0xffffffff;h=10+(s*58//2**32)
  ls.append(dict(id=i,w=w,h=h))
 return sorted(ls,key=lambda x:(-x['w']*x['h'],x['id']))
def independent_measure(items,r):
  expected={x['id']:(x['w'],x['h']) for x in items}
  used=set(); board=bytearray(240*160);area=0
  for x in r['placed']:
    i=x['id'];w,h=expected[i];assert i not in used and (x['w'],x['h'])==(w,h)
    assert x['x']>=0 and x['y']>=0 and x['x']+w<=240 and x['y']+h<=160
    for yy in range(x['y'],x['y']+h):
      start=yy*240+x['x'];end=start+w
      assert not any(board[start:end]),i
      board[start:end]=bytes([1])*w
    area+=w*h;used.add(i)
  assert not used.intersection(r['left']) and len(set(r['left']))==len(r['left']) and used.union(r['left'])==set(expected)
  assert sum(board)==area
  return area,len(used)
summary=[]
for d in data:
  seed=d['seed'];r=d['value'];items=generated(seed,24);assert r['items']==items
  a=independent_measure(items,r['a']);b=independent_measure(items,r['b']);assert a==(r['ma']['area'],r['ma']['count']);assert b==(r['mb']['area'],r['mb']['count'])
  summary.append((seed,*a,*b))
for q in extra:
  assert q['left']==[1] and [p['id'] for p in q['placed']]==[2]
print(json.dumps({'index_sha256':hashlib.sha256((p/'index.html').read_bytes()).hexdigest(),'cases':len(data),'independent_occupied_pixel_checks':len(data)*2,'meanShelfArea':statistics.mean(r[1] for r in summary),'meanCutArea':statistics.mean(r[3] for r in summary),'wins':sum(r[3]>r[1] for r in summary),'losses':sum(r[3]<r[1] for r in summary),'witnesses':[r for r in summary if r[1]>r[3]],'oversize_full_board_boundary':'PASS'},indent=2))

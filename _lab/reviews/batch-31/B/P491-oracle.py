from pathlib import Path
import json,gzip,hashlib,math,statistics,os,random,re
from playwright.sync_api import sync_playwright
raw=gzip.decompress(Path('evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==Path('evidence/experiment.sha256').read_text().strip()
archive=json.loads(raw)['samples'];assert len(archive)==192
def summarize(rects,leading,width,height):
 count=round(height/leading);assert abs(height-count*leading)<.03
 groups=[[]for _ in range(count)]
 for r in rects:
  line=int((r['y']+r['h']/2)/leading)
  assert 0<=line<count;groups[line].append((r['x'],r['x']+r['w']))
 lines=[(min(x[0]for x in g),max(x[1]for x in g))for g in groups]
 spans=[b-a for a,b in lines]
 return dict(count=count,mean=statistics.mean(spans),variance=statistics.pvariance(spans),last=spans[-1],lastRatio=spans[-1]/width,overflow=max([0]+[-a for a,b in lines]+[b-width for a,b in lines])),lines
agg={}
for sample in archive:
 v=sample['v']
 for r in sample['results']:
  m,lines=summarize(r['rects'],v['leading'],v['width'],r['height']);assert r['computed'] in (r['mode'],'wrap '+r['mode']) or r['mode']in r['computed']
  assert abs(r['width']-v['width'])<.03
  for k,x in m.items():assert abs(x-r['metrics'][k])<2e-8
  for (a,b),z in zip(lines,r['metrics']['lines']):assert abs(a-z['left'])<1e-8 and abs(b-z['right'])<1e-8
  agg.setdefault(r['mode'],[]).append(m)
rng=random.Random(491);cs=[]
words=['short','metal','thin','machine','wheel','balanced','line','microstructure','a','measure']
for i in range(40):
 lang=rng.choice(['en','zh'])
 text=' '.join(rng.choices(words,k=rng.randint(3,12)))if lang=='en'else ''.join(rng.choices(list('机械研磨测量传感器窗户纸张风雪。'),k=rng.randint(7,45)))
 cs.append([text,lang,rng.randint(140,480),rng.choice(['sans','serif']),rng.randint(18,28)])
cs += [['A'*160,'en',140,'sans',28],['山'*160,'zh',140,'serif',28],['A B C D E','en',160,'serif',18],['机械测量；校准风扇。','zh',180,'sans',20]]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':844},offline=True);q.goto(Path('index.html').resolve().as_uri())
  for i,k in enumerate(['wrap','balance','pretty']):
   a=agg[k];cells=q.locator('#stats tr').nth(i).locator('td').all_inner_texts()
   assert cells[:2]==[k,'192'];expected=[statistics.mean(x['variance']for x in a),statistics.mean(x['lastRatio']for x in a)*100,statistics.mean(x['count']for x in a),sum(x['overflow']>.5 for x in a)]
   got=[float(cells[2]),float(cells[3].rstrip('%')),float(cells[4]),int(cells[5])]
   assert all(abs(a-b)<t for a,b,t in zip(got,expected,[.006,.006,.0006,.001]))
  rs=q.evaluate("""cs=>cs.map(([t,l,w,f,s])=>{for(let [k,v] of Object.entries({text:t,lang:l,width:w,font:f,size:s}))document.getElementById(k).value=v;document.getElementById('run').click();return ['wrap','balance','pretty'].map((k,i)=>{let el=document.getElementById(k),b=el.getBoundingClientRect(),node=el.firstChild,rs=[];for(let j=0;j<t.length;j++){if(/\s/.test(t[j]))continue;let range=new Range;range.setStart(node,j);range.setEnd(node,j+1);for(let r of range.getClientRects())if(r.width>0)rs.push({x:r.x-b.x,y:r.y-b.y,w:r.width,h:r.height})}return {rects:rs,width:b.width,height:b.height,text:document.getElementById(['mWrap','mBalance','mPretty'][i]).innerText,rows:[...document.getElementById(['bWrap','bBalance','bPretty'][i]).querySelectorAll('.track span')].map(t=>t.innerText),page:document.documentElement.scrollWidth}})})""",cs)
  for (text,l,width,f,s),rr in zip(cs,rs):
   for z in rr:
    m,lines=summarize(z['rects'],s*1.5,width,z['height'])
    nums=re.findall(r'[\d.]+',z['text']);assert len(nums)==4
    for x,y,tol in zip(map(float,nums),[m['count'],m['variance'],m['lastRatio']*100,m['overflow']],[.001,.06,.06,.06]):assert abs(x-y)<tol
    assert len(z['rows'])==m['count'] and z['page']<=w
    for j,(a,b1) in enumerate(lines):
     rr2=z['rows'][j];assert rr2.startswith(f'{j+1}: ')and abs(float(rr2.split(': ')[1][:-2])-(b1-a))<.06
  print(w,'PASS 192 archived line-geometry/aggregate summary checks and 44 fresh actual visible configurations (132 layouts), independent Range rectangle reconstruction and UI line metrics')
  q.close()
 b.close()

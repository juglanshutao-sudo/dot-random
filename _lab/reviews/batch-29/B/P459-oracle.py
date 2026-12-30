from pathlib import Path
import json,os,itertools,random,collections
from playwright.sync_api import sync_playwright
def u16(s):return len(s.encode('utf-16-le'))//2
def enumerated_parts(text,breaks):
 prefix=[0]
 for c in text:prefix.append(prefix[-1]+u16(c))
 assert all(b in prefix for b in breaks)
 split=[0]+[prefix.index(b) for b in breaks]+[len(text)]
 return [text[a:b] for a,b in zip(split,split[1:])]
def manual_regex(text):
 i=0;out=[];p='.!?。！？…';ws=' \r\n\t'
 while i<len(text):
  if text[i] not in p:i+=1;continue
  while i<len(text) and text[i] in p:i+=1
  while i<len(text) and text[i] in ws:i+=1
  if i<len(text):out.append(u16(text[:i]))
 return out
def metrics(a,b):
 x,y=set(a),set(b);t=len(x&y);p=len(y-x);n=len(x-y)
 return dict(tp=t,fp=p,fn=n,precision=t/(t+p) if t+p else None,recall=t/(t+n) if t+n else None,f1=2*t/(2*t+p+n) if 2*t+p+n else None)
def verify(r,ns):
 text=r['text'];truth=[];off=0
 for s in r['labels'][:-1]:off+=u16(s);truth.append(off)
 assert text==''.join(r['labels']) and ns['joins']==text
 assert ns['idx'][0]==0 and ns['idx'][1:]==r['native']
 assert ns['resolved']==r['resolved'] and ns['parts']==r['nativeParts']
 rb=manual_regex(text)
 assert r['regex']==rb and r['expected']==truth
 assert r['regexParts']==enumerated_parts(text,rb) and r['nativeParts']==enumerated_parts(text,r['native'])
 assert r['nativeScore']==metrics(truth,r['native']) and r['regexScore']==metrics(truth,rb)
raw=json.loads(Path('evidence/experiment.json').read_text());archive=raw['samples'];assert len(archive)==24
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  q=b.new_page(viewport={'width':w,'height':844},offline=True);q.goto(Path('index.html').resolve().as_uri())
  actual=q.evaluate('experiment()');assert actual==archive
  rng=random.Random(459)
  cs=[(loc,parts) for loc in ('en-US','de-DE','zh-CN','ja-JP') for parts in [['🌿. ','😀! ','终'],['.','!','？','\nA'],['word 1.2.',' Dr. A.'],['e\u0301\u200d😀? ','“Really?”',' end'],['🧑‍🔬'*5+'。\n','a…… ','終わり'],['a'*6000],['a'],['a. b? ','c!\n','d']]+[[''.join(rng.choices(['A','b','🌿','!','。','?','…',' ','\n'],k=6)).strip() or 'x' for j in range(3)]for i in range(12)]]
  values=q.evaluate("""cs=>cs.map(([l,a])=>{const r=Model.run(l,a);return {...r,labels:a}})""",cs)
  records=actual+values
  natives=q.evaluate("""rs=>rs.map(r=>{let s=new Intl.Segmenter(r.locale,{granularity:'sentence'}),a=[...s.segment(r.text)];return {idx:a.map(x=>x.index),joins:a.map(x=>x.segment).join(''),resolved:s.resolvedOptions().locale,parts:a.map(x=>x.segment)}})""",records)
  for r,z in zip(records,natives):verify(r,z)
  # Independent aggregate counters by each language and all rows, compared to actual table DOM
  for row,loc in enumerate(('en-US','de-DE','zh-CN','ja-JP','合计')):
   sub=[r for r in actual if loc=='合计' or r['locale']==loc]
   for i,k in enumerate(('nativeScore','regexScore')):
    t,pn,n=[sum(r[k][s]for r in sub)for s in ('tp','fp','fn')]
    cells=q.locator('#stats tr').nth(2*row+i).locator('td').all_inner_texts()
    assert cells[:5]==[loc,['Intl','正则'][i],str(t),str(pn),str(n)]
  assert q.evaluate('document.documentElement.scrollWidth<=innerWidth')
  print(w,'PASS',len(records),'native segment index/reconstruction, manual regex scanning, UTF16 counts, independent score and aggregate DOM parity, 80 new boundary/Unicode cases')
  q.close()
 b.close()

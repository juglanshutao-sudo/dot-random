import os,pathlib,json,re
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
def u16(s):return len(s.encode('utf-16-le'))//2
def score(t,p):
 t,p=set(t),set(p);tp=len(t&p);fp=len(p-t);fn=len(t-p)
 return dict(tp=tp,fp=fp,fn=fn,precision=tp/(tp+fp) if tp+fp else None,recall=tp/(tp+fn) if tp+fn else None,f1=2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else None)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':900},offline=True);errs=[];page.on('pageerror',lambda e:errs.append(str(e)));page.goto((root/'index.html').as_uri())
  assert page.locator('#out').is_visible();records=page.evaluate('experiment()');assert len(records)==24
  for r in records:
   t=r['text'];truth=[u16(''.join(r['labels'][:i])) for i in range(1,len(r['labels']))];reg=[u16(t[:m.end()]) for m in re.finditer(r'[.!?。！？…]+[ \t\r\n]*',t) if m.end()<len(t)];native=[u16(''.join(r['nativeParts'][:i])) for i in range(1,len(r['nativeParts']))]
   assert ''.join(r['nativeParts'])==''.join(r['regexParts'])==''.join(r['labels'])==t
   assert r['expected']==truth and r['regex']==reg and r['native']==native
   assert r['nativeScore']==score(truth,native) and r['regexScore']==score(truth,reg)
  page.locator('#labels').fill('["a"]');assert page.locator('#out').is_hidden();page.locator('#run').click();assert page.locator('#out').is_visible() and 'F1 —' in page.locator('#nativeScore').inner_text()
  page.locator('#labels').fill('[""]');page.locator('#run').click();assert page.locator('#out').is_hidden()
  page.locator('#labels').fill(json.dumps(['🌟? ','A. B.'],ensure_ascii=False));page.locator('#run').click();assert page.locator('#out').is_visible()
  page.locator('#labels').fill(json.dumps(['a'*6000]));page.locator('#run').click();assert page.locator('#out').is_visible();assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  page.locator('#case').select_option('2');assert page.locator('#out').is_visible()
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth') and not errs,errs
  if w==1440:(root/'evidence/experiment.json').write_text(json.dumps({'browser':b.version,'ua':page.evaluate('navigator.userAgent'),'samples':records},ensure_ascii=False,indent=2))
  page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True);page.close()
 b.close()
print('48 native labelled-corpus comparisons across widths; independently recounted UTF16 offsets and TP/FP/FN; empty metrics, input edits, emoji and max length PASS')

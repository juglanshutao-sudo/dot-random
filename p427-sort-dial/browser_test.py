import os,json,gzip,hashlib,pathlib,itertools
from playwright.sync_api import sync_playwright
root=pathlib.Path(__file__).parent
rows=[]
datasets=[['file'+str(n) for n in [100,2,20,1,10,3,11,0,12,99]]+['file02','file0002'],['a','A','ä','å','Ä','z','ö','O','é','e','é','É','i','I','ı','İ'],['章10','章2','章02','章1','alpha','Alpha','ä','A','β','B','阿','中']]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 meta={'version':b.version}
 for w in [1440,320]:
  page=b.new_page(viewport={'width':w,'height':850},offline=True)
  errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.goto((root/'index.html').as_uri())
  for i,(loc,num,sense,items) in enumerate(itertools.product(['en','de','sv','fr','tr','zh'],[False,True],['base','accent','case','variant'],datasets)):
   r=page.evaluate('([a,l,n,s])=>{let r=Model.run(a,l,n,s),c=new Intl.Collator(l,{numeric:n,sensitivity:s});return {...r,pairs:a.map(x=>a.map(y=>Math.sign(c.compare(x,y))))}}',[items,loc,num,sense])
   rows.append(dict(w=w,items=items,loc=loc,numeric=num,sensitivity=sense,**r))
  page.locator('#list').fill('file10\nfile2\nfile02')
  assert page.locator('#results').is_hidden();page.locator('#run').click()
  assert page.locator('#collator li').first.inner_text().startswith('file2 ')
  page.locator('#list').fill('W'*500+'\nA');page.locator('#run').click()
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
  page.locator('#list').fill('\n'.join(datasets[1]+datasets[0]));page.locator('#run').click()
  assert not errors
  page.screenshot(path=str(root/'evidence'/('desktop.png' if w==1440 else 'mobile.png')),full_page=True)
  page.close()
 b.close()
raw=json.dumps(dict(meta=meta,rows=rows),ensure_ascii=False,indent=1).encode()
(root/'evidence/experiment.json.gz').write_bytes(gzip.compress(raw,mtime=0))
(root/'evidence/experiment.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n')
print('PASS native chromium',meta,len(rows),'rows; both viewport UI, long, stale')

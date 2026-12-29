from pathlib import Path
from playwright.sync_api import sync_playwright
import os, json
base=Path(__file__).resolve().parents[4]
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.environ['CHROME_BIN'],headless=True,args=['--no-sandbox'])
 page=browser.new_page(viewport={'width':1280,'height':900}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.goto((base/'p23-rectangle-packing/index.html').as_uri())
 result=page.evaluate('''()=>{let count=0,shelfWins=0,otherWins=0,tie=0;function oracle(items,r){const occ=new Uint8Array(240*160),seen=new Set;let area=0;for(let a of r.placed){const o=items.find(q=>q.id===a.id);if(!o||a.w!==o.w||a.h!==o.h||seen.has(a.id)||a.x<0||a.y<0||a.x+a.w>240||a.y+a.h>160)throw Error('invalid bounds or identity');seen.add(a.id);for(let y=a.y;y<a.y+a.h;y++)for(let x=a.x;x<a.x+a.w;x++){const k=y*240+x;if(occ[k])throw Error('collision');occ[k]=1;area++;}}for(let id of r.left){if(seen.has(id)||!items.some(x=>x.id===id))throw Error('bad leftover');seen.add(id)}if(seen.size!==items.length)throw Error('lost item');return area}for(let i=0;i<100;i++)for(let order of ['area','arrival','height']){const r=compare((8765432+i*65537)>>>0,4+i%57,order);const a=oracle(r.items,r.a),b=oracle(r.items,r.b);if(a!==r.ma.area||b!==r.mb.area)throw Error('area mismatch');if(a>b)shelfWins++;else if(a<b)otherWins++;else tie++;count++}return{count,shelfWins,otherWins,tie}}''')
 assert not errors, errors
 print(json.dumps(result));assert result['count']==300;assert result['shelfWins']>0 and result['otherWins']>0
 browser.close()

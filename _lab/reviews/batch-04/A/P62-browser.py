from pathlib import Path
import sys,os,json,struct
from playwright.sync_api import sync_playwright
p=Path(sys.argv[1]).resolve()
raw=b'AAABBC'
rle=b'DRL1'+struct.pack('>I',6)+b'\x03A\x02B\x01C'
# Tie min-symbol A precedes combined C/B node; A=0,C=10,B=11.
bits='000111110';payload=bytes([0x1f,0])
huf=b'DHF1'+struct.pack('>IH',6,3)+b''.join(struct.pack('>BI',a,v) for a,v in [(65,3),(66,2),(67,1)])+struct.pack('>I',len(bits))+payload
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
 for w,h in [(320,720),(1440,900)]:
  pg=b.new_page(viewport={'width':w,'height':h},accept_downloads=True,offline=True);errs=[];net=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:net.append(r.url) if r.url.startswith(('http://','https://')) else None)
  pg.goto((p/'index.html').as_uri())
  pg.locator('#rawFile').set_input_files({'name':'test.bin','mimeType':'application/octet-stream','buffer':raw})
  pg.wait_for_function("document.getElementById('source').innerText.includes('6 bytes')")
  for button,expected in [('rle',rle),('huf',huf)]:
   with pg.expect_download() as d:pg.locator('#'+button).click()
   assert Path(d.value.path()).read_bytes()==expected,(button,Path(d.value.path()).read_bytes().hex(),expected.hex())
   pg.locator('#decodeFile').set_input_files({'name':'custom.bin','mimeType':'application/octet-stream','buffer':expected})
   pg.wait_for_function("!document.getElementById('saveDecoded').disabled")
   with pg.expect_download() as dec:pg.locator('#saveDecoded').click()
   assert Path(dec.value.path()).read_bytes()==raw
  bad=b'DRL1'+struct.pack('>I',32769)
  pg.locator('#decodeFile').set_input_files({'name':'invalid.bin','mimeType':'application/octet-stream','buffer':bad})
  pg.wait_for_function("document.getElementById('decStatus').innerText.includes('过大')")
  assert pg.locator('#saveDecoded').is_disabled()
  pg.locator('#text').fill('雪🐧');assert pg.locator('#rle').is_disabled();pg.locator('#textRun').click()
  assert pg.locator('#metrics b').first.inner_text()==str(len('雪🐧'.encode()))
  pg.locator('#empty').click();assert pg.locator('#metrics b').all_inner_texts()[:3]==['0','8','14']
  with pg.expect_download() as d:pg.locator('#export').click()
  assert json.loads(Path(d.value.path()).read_text())==json.loads((p/'evidence/experiment.json').read_text())
  assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  assert not errs and not net,(errs,net)
  print(w,'px: hand-packed RLE/Huffman bytes equal downloaded files, re-import byte exact, invalid declared length rejects, Unicode UTF8 size, empty header sizes, exact archive export, no HTTP/errors/overflow')
  pg.close()
 b.close()

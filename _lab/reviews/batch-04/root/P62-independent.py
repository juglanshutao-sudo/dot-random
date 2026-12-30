import json,sys,collections,heapq,itertools,math,struct
from pathlib import Path
p=Path(sys.argv[1]);rows=json.loads((p/'evidence/experiment.json').read_text());assert len(rows)==72
for r in rows:
 s=r['seed'];n=r['n'];b=[]
 def rand():
  global s;s=(1664525*s+1013904223)%2**32;return s/2**32
 if r['kind']=='runs':
  while len(b)<n:
   k=int(rand()*80)+1;v=int(rand()*16);b.extend([v]*min(k,n-len(b)))
 elif r['kind']=='uniform':b=[int(rand()*256) for _ in range(n)]
 else:b=[int(rand()*4) if rand()<.8 else int(rand()*32) for _ in range(n)]
 # Independent length oracle: split each maximal run; Huffman optimal weighted bit count equals total pair merge weights.
 nr=sum(math.ceil(len(list(g))/255) for _,g in itertools.groupby(b));hist=collections.Counter(b);h=list(hist.values());heapq.heapify(h);bits=0
 while len(h)>1:
  t=heapq.heappop(h)+heapq.heappop(h);bits+=t;heapq.heappush(h,t)
 expected=(8+2*nr,14+5*len(hist)+math.ceil(bits/8),bits)
 assert expected==(r['rle'],r['huf'],r['hufBits']),(r,expected);assert r['rlePayload']==2*nr and r['hufPayload']==math.ceil(bits/8) and r['verified']
print('Independent run counts and Huffman merge-cost oracle: all 72 experiment lengths, header/payload and bit lengths matched')
def decode(x):
 n=struct.unpack_from('>I',x,4)[0]
 if x[:4]==b'DRL1':
  raw=b''.join(bytes([x[i+1]])*x[i] for i in range(8,len(x),2));assert len(raw)==n;return raw
 assert x[:4]==b'DHF1';k=struct.unpack_from('>H',x,8)[0];q=[]
 for i in range(k):
  c=x[10+i*5];f=struct.unpack_from('>I',x,11+i*5)[0];heapq.heappush(q,(f,c,c))
 while len(q)>1:
  a=heapq.heappop(q);b=heapq.heappop(q);heapq.heappush(q,(a[0]+b[0],min(a[1],b[1]),(a[2],b[2])))
 bits=struct.unpack_from('>I',x,10+5*k)[0];data=x[14+5*k:];assert len(data)==math.ceil(bits/8)
 if not q:assert n==0 and bits==0;return b''
 t=q[0][2];v=t;out=[]
 if isinstance(t,int):assert bits==0;return bytes([t])*n
 for i in range(bits):
  v=v[(data[i//8]>>(7-i%8))&1]
  if isinstance(v,int):out.append(v);v=t
 assert len(out)==n and v==t;return bytes(out)
if __name__=='__main__' and len(sys.argv)>2:
 from playwright.sync_api import sync_playwright
 import os
 raw=bytes(range(256))+b'Z'*600+b'\x00\xff'*60
 with sync_playwright() as w:
  b=w.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
  for width,height in ((320,720),(1440,1000)):
   c=b.new_context(viewport={'width':width,'height':height},accept_downloads=True,offline=True);q=c.new_page();errs=[];url=[];q.on('pageerror',lambda e:errs.append(str(e)));q.on('request',lambda e:url.append(e.url));q.goto((p/'index.html').as_uri());q.locator('#rawFile').set_input_files({'name':'fixture.bin','mimeType':'application/octet-stream','buffer':raw});q.locator('#verify').wait_for(state='visible');assert '逐字节一致' in q.locator('#verify').inner_text()
   for sel in ('rle','huf'):
    with q.expect_download() as d:q.locator('#'+sel).click()
    enc=Path(d.value.path()).read_bytes();assert decode(enc)==raw
   assert not errs and all(z.startswith(('file:','data:','blob:')) for z in url);assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1');print(width,'independent Python decoding of actual 976-byte fixture downloads and layout PASS');c.close()
  b.close()

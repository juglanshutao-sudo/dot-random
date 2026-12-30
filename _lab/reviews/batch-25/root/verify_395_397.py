import gzip,hashlib,json,os,sys
from pathlib import Path
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching
from playwright.sync_api import sync_playwright

root=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
def head(major,n):
    if n<24:return bytes([major*32+n])
    width=1 if n<256 else 2 if n<65536 else 4 if n<2**32 else 8
    return bytes([major*32+{1:24,2:25,4:26,8:27}[width]])+n.to_bytes(width,'big')
def enc(x):
    if x is None:return b'\xf6'
    if isinstance(x,bool):return b'\xf5' if x else b'\xf4'
    if isinstance(x,int):return head(0,x) if x>=0 else head(1,-1-x)
    if isinstance(x,str):
        b=x.encode();return head(3,len(b))+b
    if isinstance(x,list):return head(4,len(x))+b''.join(map(enc,x))
    if isinstance(x,dict):return head(5,len(x))+b''.join(enc(k)+enc(v) for k,v in x.items())
    raise ValueError(x)
p=next(root.glob('p395-*'));raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment-original.sha256').read_text().split()[0]
rows=json.loads(raw);assert len(rows)==108 and len({(x['seed'],x['n'],x['profile']) for x in rows})==108
for r in rows:
    assert enc(r['data'])==bytes(r['bytes']);assert len(r['bytes'])==r['cborBytes'];assert len(json.dumps(r['data'],ensure_ascii=False,separators=(',',':')).encode())==r['jsonBytes']
print('P395 independent exact CBOR bytes, JSON lengths, raw SHA: 108/108; smaller',sum(x['cborBytes']<x['jsonBytes'] for x in rows))
p2=next(root.glob('p397-*'));raw=gzip.decompress((p2/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p2/'evidence/experiment.sha256').read_text().split()[0]
rows=json.loads(raw);assert len(rows)==120 and len({(x['n'],x['p'],x['seed']) for x in rows})==120
wins=[0,0,0]
for r in rows:
    n=r['n'];edges=set(map(tuple,r['e']));ri=[x for x,y in edges];ci=[y for x,y in edges];a=csr_matrix(([1]*len(edges),(ri,ci)),shape=(n,n));opt=sum(maximum_bipartite_matching(a,perm_type='column')>=0)
    for k in ['dfs','hk']:
        m=r[k];assert m['size']==opt
        pairs=[(u,v) for u,v in enumerate(m['match']) if v>=0]
        # matching orientation determined by checking edges on both candidate orientations
        assert len(pairs)==opt and len(set(v for u,v in pairs))==opt
        assert all(t in edges for t in pairs) or all((v,u) in edges for u,v in pairs)
        l=set(m['cover']['L']);rr=set(m['cover']['R']);assert len(l)+len(rr)==opt and all(u in l or v in rr for u,v in edges)
    a=r['dfs']['scans'];b=r['hk']['bfsScans']+r['hk']['dfsScans'];wins[0 if b<a else 1 if b>a else 2]+=1
print('P397 SciPy independent optimum, actual matching and vertex-cover certificates: 240/240; HK fewer/more/tie',wins)
if os.environ.get('RUN_BROWSER'):
 with sync_playwright() as s:
    b=s.chromium.launch(executable_path=os.environ['CHROME_BIN'],args=['--no-sandbox'])
    for width in [1440,320]:
      q=b.new_page(offline=True,viewport={'width':width,'height':900},accept_downloads=True);err=[];net=[];q.on('pageerror',lambda e:err.append(str(e)));q.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
      q.goto((p/'index.html').as_uri());q.locator('#profile').select_option('nested');q.locator('#n').fill('37');q.locator('#run').click()
      with q.expect_download() as d:q.locator('#download').click()
      r=json.loads(d.value.path().read_text());assert len(r['data'])==37 and enc(r['data'])==bytes(r['bytes'])
      assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1');q.locator('#n').fill('');assert q.locator('#result').is_hidden() and q.locator('#download').is_disabled()
      q.goto((p2/'index.html').as_uri());q.locator('#l').fill('19');q.locator('#r').fill('7');q.locator('#p').fill('1');q.locator('#run').click();assert 'DFS匹配 7；HK匹配 7' in q.locator('#result').inner_text()
      assert q.evaluate('document.documentElement.scrollWidth<=innerWidth+1');assert not err,err;assert not net,net;q.close();print(width,'actual offline user entry P395/P397 PASS')
    b.close()

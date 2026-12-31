from native import *
from importlib.machinery import SourceFileLoader
R=SourceFileLoader('R',str(Path(__file__).with_name('P647-oracle.py'))).load_module()
with pages() as b:
 for w in [1440,320]:
  p,e,req=open_page(b,w)
  def pix(id):return p.locator('#'+id).evaluate("c=>Array.from(c.getContext('2d').getImageData(0,0,c.width,c.height).data).filter((_,i)=>i%4===0)")
  for n,t,k in [(32,'constant',2),(64,'spots',10),(64,'bimodal',5)]:
   for id,v in [('n',n),('type',t),('p',k)]:p.select_option('#'+id,value=str(v))
   assert p.locator('#csv').is_disabled();p.click('#run');raw=pix('orig');r=R.ref(raw,k);assert pix('eq')==r['eq'] and pix('st')==r['st']
   assert p.locator('#status').inner_text()==f"完成 {n*n} 像素；拉伸区间 [{r['lo']}, {r['hi']}]，截断 {r['clipped']} 像素。"
  with p.expect_download() as dl:p.click('#csv')
  csv=Path(dl.value.path()).read_text().splitlines();assert len(csv)==257 and csv[0]=='gray,original,equalized,stretched';assert [list(map(int,line.split(',')))for line in csv[1:]]==[[i,r['metrics']['orig']['hist'][i],r['metrics']['eq']['hist'][i],r['metrics']['st']['hist'][i]]for i in range(256)]
  done(p,e,req,w,'3 real native canvas outputs vs independent all pixels, stale/constant, actual exact 256-row CSV')

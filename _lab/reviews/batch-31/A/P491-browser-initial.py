import sys,json,gzip,re,math
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P491-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();rows=json.loads(gzip.decompress((p/'evidence/experiment.json.gz').read_bytes()))['samples']
# No project functions called. Render separate actual DOM element with equivalent standards-defined CSS.
JS="""([v,mode])=>{let probe=document.createElement('div');probe.lang=v.lang;probe.style.cssText='position:absolute;left:-10000px;top:0;visibility:hidden;display:block;box-sizing:content-box;padding:0;margin:0;border:0;white-space:normal;overflow-wrap:normal;word-break:normal;hyphens:none;text-align:left;direction:ltr;font-weight:400;letter-spacing:normal;';Object.assign(probe.style,{width:v.width+'px',fontFamily:v.font==='sans'?'Arial, sans-serif':'Times New Roman, serif',fontSize:v.size+'px',lineHeight:v.leading+'px',textWrap:mode});probe.textContent=v.text;document.body.append(probe);let box=probe.getBoundingClientRect(),node=probe.firstChild,rects=[];for(let i=0;i<v.text.length;i++){if(/\\s/.test(v.text[i]))continue;let range=document.createRange();range.setStart(node,i);range.setEnd(node,i+1);let r=range.getBoundingClientRect();if(r.width>0)rects.push({index:i,x:r.x-box.x,y:r.y-box.y,w:r.width,h:r.height})}let result={mode,computed:getComputedStyle(probe).textWrap,computedFont:getComputedStyle(probe).fontFamily,height:box.height,width:box.width,rects};probe.remove();return result}"""
def dom(pg,v,mode):return pg.evaluate(JS,[v,mode])
def geometry(a,b):
    assert a['computed']==b['computed'] and a['computedFont']==b['computedFont']
    assert abs(a['height']-b['height'])<.02 and abs(a['width']-b['width'])<.02
    assert len(a['rects'])==len(b['rects'])
    for x,y in zip(a['rects'],b['rects']):
        assert x['index']==y['index'] and all(abs(x[k]-y[k])<.02 for k in ('x','y','w','h')),(x,y,a['mode'])
for width in (320,1440):
    with page_at(p,width) as pg:
        actual=pg.evaluate('experiment()');assert len(actual)==192
        # Direct separately constructed DOM native layouts against archive and project actual output.
        for a,b in zip(rows,actual):
            assert a['v']==b['v'] and a['label']==b['label']
            for r,z in zip(a['results'],b['results']):
                geometry(r,z);M.check(a['v'],z)
                independently=dom(pg,a['v'],r['mode'])
                try:geometry(r,independently)
                except AssertionError as e:print('configuration',a['v'],r['mode'],flush=True);raise
                m=M.oracle(a['v'],independently);assert abs(m['variance']-r['metrics']['variance'])<.02
        for text,lang,px,font,size in [('A microstructurecharacterization label needs room','en',140,'sans',28),('山'*160,'zh',140,'serif',28),('精确测量、稳定校准与清晰记录','zh',480,'sans',18),('Quiet machines make thoughtful designs','en',220,'serif',24)]:
            v=dict(text=text,lang=lang,width=px,font=font,size=size,leading=size*1.5)
            pg.locator('#text').fill(text);pg.locator('#lang').select_option(lang);pg.locator('#width').fill(str(px));pg.locator('#font').select_option(font);pg.locator('#size').fill(str(size));assert pg.locator('#out').is_hidden()
            pg.locator('#run').click();assert pg.locator('#out').is_visible()
            for mode in ('wrap','balance','pretty'):
                d=dom(pg,v,mode);m=M.oracle(v,d);title=mode.capitalize()
                actual=pg.locator('#m'+title).inner_text()
                match=re.fullmatch(r'(\d+) 行 · 方差 ([\d.]+) · 末行 ([\d.]+)% · 溢出 ([\d.]+)px',actual)
                assert match,actual
                got=list(map(float,match.groups()))
                assert got[0]==m['count'] and abs(got[1]-m['variance'])<=.05001 and abs(got[2]-100*m['lastRatio'])<=.05001 and abs(got[3]-m['overflow'])<=.05001
                assert pg.locator('#b'+title+' .track').count()==m['count']
                texts=pg.locator('#b'+title+' .track span').all_inner_texts()
                for i,s in enumerate(texts):assert abs(float(s.split()[1][:-2])-m['lines'][i]['width'])<=.05001
            fit(pg,width)
        pg.locator('#width').fill('481');pg.locator('#run').click();assert pg.locator('#out').is_hidden()
        pg.locator('#width').fill('220');pg.locator('#text').fill('');pg.locator('#run').click();assert pg.locator('#out').is_hidden()
        pg.locator('#experiment').click();assert pg.locator('#stats tr').count()==3
    print('PASS',sha(p),width,'192 independently constructed native DOM conditions ×3 modes; all rects/metrics, 4 visible custom long/Chinese/boundary cases, invalid/stale, no overflow/network/errors')

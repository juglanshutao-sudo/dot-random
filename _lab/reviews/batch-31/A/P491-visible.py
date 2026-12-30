import sys,json,gzip,re,math
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P491-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();rows=json.loads(gzip.decompress((p/'evidence/experiment.json.gz').read_bytes()))['samples']
# Recompute native Range geometry of the actual visible DOM (not author metrics).
JS="""([v,mode])=>{let probe=document.getElementById(mode);let box=probe.getBoundingClientRect(),node=probe.firstChild,rects=[];for(let i=0;i<v.text.length;i++){if(/\\s/.test(v.text[i]))continue;let range=document.createRange();range.setStart(node,i);range.setEnd(node,i+1);for(let rect of range.getClientRects())if(rect.width>0)rects.push({index:i,x:rect.x-box.x,y:rect.y-box.y,w:rect.width,h:rect.height})}return {mode,computed:getComputedStyle(probe).textWrap,computedFont:getComputedStyle(probe).fontFamily,height:box.height,width:box.width,rects}}"""
def dom(pg,v,mode):return pg.evaluate(JS,[v,mode])
def geometry(a,b):
    assert a['computed']==b['computed'] and a['computedFont']==b['computedFont']
    assert abs(a['height']-b['height'])<.02 and abs(a['width']-b['width'])<.02
    assert len(a['rects'])==len(b['rects'])
    for x,y in zip(a['rects'],b['rects']):
        assert x['index']==y['index'] and all(abs(x[k]-y[k])<.02 for k in ('x','y','w','h')),(x,y,a['mode'])
for width in (320,1440):
    with page_at(p,width) as pg:
        pg.set_default_timeout(120000)
        actual=pg.evaluate('experiment()');assert len(actual)==192
        # Direct separately constructed DOM native layouts against archive and project actual output.
        for a,b in zip(rows,actual):
            assert a['v']==b['v'] and a['label']==b['label']
            for r,z in zip(a['results'],b['results']):
                geometry(r,z);M.check(a['v'],z)
        for text,lang,px,font,size in [('A microstructurecharacterization label needs room','en',140,'sans',28),('山'*160,'zh',140,'serif',28),('精确测量、稳定校准与清晰记录','zh',480,'sans',18),('Quiet machines make thoughtful designs','en',220,'serif',24),('A microstructurecharacterization label needs room','en',160,'sans',18),('从一张绘图开始理解机械结构中的力与运动','zh',220,'sans',24),('A patient maker checks each corner and records the results before the final inspection','en',300,'serif',18),('风从纸上吹过小城的屋顶','zh',160,'serif',24)]:
            v=dict(text=text,lang=lang,width=px,font=font,size=size,leading=size*1.5)
            pg.evaluate('v=>{for(let [k,val] of Object.entries({text:v.text,lang:v.lang,width:v.width,font:v.font,size:v.size})){let e=document.getElementById(k);e.value=String(val);e.dispatchEvent(new Event("input",{bubbles:true}))}if(!document.getElementById("out").hidden)throw Error("stale");document.getElementById("run").click()}',v);assert pg.locator('#out').is_visible()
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
    print('PASS',sha(p),width,'192 native project actual experiment conditions ×3 replayed and independent metrics; 8 direct actual visible DOM cases with independent Range and metric checks, invalid/stale, no overflow/network/errors',flush=True)

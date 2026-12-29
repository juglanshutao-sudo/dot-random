"""Independent live file:// browser checks, not using author test helpers."""
import argparse,csv,io,json,math,os,re,sys,tempfile,traceback
from collections import deque,defaultdict
from pathlib import Path
from playwright.sync_api import sync_playwright
args=argparse.ArgumentParser()
args.add_argument('project',nargs='+',choices=['P17','P18','P19','P20','P21','P22','P23','P24'])
args.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[4])
args.add_argument('--screens',type=Path,default=None)
opt=args.parse_args()
root=opt.root.resolve()
projects=dict(P17='p17-rc-transient',P18='p18-tolerance-stack',P19='p19-gear-ratio',P20='p20-arm-workspace',P21='p21-loop-puzzle',P22='p22-crate-route',P23='p23-rectangle-packing',P24='p24-contour-ink')
results=[]
def close(a,b,tol=1e-8):
    assert abs(float(a)-b)<=tol*max(1,abs(b)),f'{a} != {b}'
def fill(page,kwargs):
    for k,v in kwargs.items():page.locator('#'+k).fill(str(v))
def download(page,selector='#export'):
    with page.expect_download() as pending:page.locator(selector).click()
    with tempfile.TemporaryDirectory() as d:
        f=Path(d)/'export.csv';pending.value.save_as(f)
        content=f.read_text()
    return list(csv.DictReader(io.StringIO(content)))
def widths(page):
    for w in (320,390,768,1440):
        page.set_viewport_size({'width':w,'height':900})
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),f'Horizontal overflow at {w}'
def finite_rows(rows,skip=()):
    assert rows
    for r in rows:
        for k,v in r.items():
            if k in skip or v=='':continue
            assert math.isfinite(float(v)),f'nonfinite {k}: {v}'
def p17(page):
    d={'R':47,'C':220,'v0':-4,'steps':'duration_ms,voltage_v\n5,7\n13,-2\n17,0\n42,5'}
    fill(page,d);page.locator('#run').click()
    rows=download(page);finite_rows(rows)
    assert len(rows)>=404
    for r in rows:
        close(float(r['vc_v'])+float(r['vr_v']),float(r['vs_v']))
        close(float(r['vr_v']),float(r['current_a'])*47)
    prev=-4
    for i,(ms,v) in enumerate([(5,7),(13,-2),(17,0),(42,5)]):
        initial=prev;prev=v+(prev-v)*math.exp(-ms/1000/(47*220e-6))
        q=[r for r in rows if int(r['segment'])==i+1]
        assert len(q)>=101
        close(q[0]['vc_v'],initial);close(q[-1]['vc_v'],prev)
    assert '残差' in page.locator('#balance').inner_text()
    page.locator('#cursor').fill('500');assert 'vC' in page.locator('#info').inner_text()
    page.locator('#R').fill('0');assert page.locator('#export').is_disabled() and page.locator('#cursor').is_disabled()
    page.locator('#run').click();assert page.locator('#status').get_attribute('data-error') is not None
    page.locator('#R').fill('1000');page.locator('#C').fill('1000');page.locator('#discharge').click()
    assert float(download(page)[0]['current_a'])<0
    return dict(export_rows=len(rows),final_v=prev)
def p18(page):
    fill(page,{'parts':'name,sign,nominal_mm,tolerance_mm,corr_sign\nA,1,10,1,1\nB,1,10,1,1','rho':.5,'seed':31,'lower':19.5,'upper':20.5})
    page.locator('#n').select_option('10000');page.locator('#run').click()
    rows=download(page);finite_rows(rows)
    assert len(rows)==10000
    vals=[float(x['gap_mm']) for x in rows]
    assert min(vals)>=18 and max(vals)<=22 and vals==sorted(vals)
    rate=sum(19.5<=v<=20.5 for v in vals)/len(vals)
    assert abs(rate-.34375)<.025,rate
    page.locator('#seed').fill('32');assert page.locator('#export').is_disabled()
    # Decimal equality regression is exact engineering nominal case: no statistical ambiguity.
    fill(page,{'parts':'name,sign,nominal_mm,tolerance_mm,corr_sign\nA,1,0.1,0,1\nB,1,0.2,0,-1','lower':.3,'upper':.3})
    page.locator('#n').select_option('1000');page.locator('#run').click()
    row_text=page.locator('#result').inner_text()
    assert re.search(r'合格样本%\s*100(?:\s|$)',row_text),repr(row_text)
    v=download(page);assert len(v)==1000
    for x in v:close(x['gap_mm'],.3)
    return dict(analytic_rate=.34375,simulated_rate=rate,decimal_equality='100%')
def p19(page):
    fill(page,{'target':1.5,'mod':2,'minTeeth':20,'maxTeeth':30,'minCenter':50,'maxCenter':50,'maxError':0,'inputRPM':1500})
    page.locator('#run').click()
    rows=download(page);finite_rows(rows)
    assert len(rows)==1
    r=rows[0];assert (r['driver_teeth'],r['driven_teeth'])==('20','30')
    close(r['center_mm'],50);close(r['driven_rpm_magnitude'],1000)
    page.locator('#target').fill('1.43');assert page.locator('#export').is_disabled()
    page.locator('#run').click();assert page.locator('#export').is_disabled() and '没有' in page.locator('#status').inner_text()
    fill(page,{'minCenter':1000,'maxCenter':1001});page.locator('#run').click()
    assert '无解' in page.locator('#status').inner_text() and page.locator('#export').is_disabled()
    page.locator('#preset').click();assert len(download(page))>0
    return dict(exact_pair=[20,30],center=50,rpm=1000)
def p20(page):
    fill(page,{'l1':37,'l2':52,'x':25,'y':40});page.locator('#run').click()
    rows=download(page);finite_rows(rows)
    assert len(rows)==2
    for r in rows:
        q1=math.radians(float(r['q1_deg']));q2=math.radians(float(r['q2_deg']))
        close(37*math.cos(q1)+52*math.cos(q1+q2),25)
        close(37*math.sin(q1)+52*math.sin(q1+q2),40)
        close(r['det_j_mm2'],37*52*math.sin(q2))
    assert float(rows[0]['q2_deg'])*float(rows[1]['q2_deg'])<0
    page.locator('#x').fill('1000');assert page.locator('#export').is_disabled()
    page.locator('#run').click();assert '不可达' in page.locator('#metrics').inner_text()
    page.locator('#outer').click();assert len(download(page))==1
    page.locator('#origin').click();assert '无穷多' in page.locator('#metrics').inner_text() and page.locator('#export').is_disabled()
    page.locator('summary').filter(has_text='正运动学').click()
    fill(page,{'q1':23,'q2':-76});page.locator('#fk').click()
    rows=download(page);assert len(rows)==2
    return dict(solution_count=2,branch_check=True)
def loop_boundary(shape):
    H=len(shape);W=len(shape[0]);occupied={(x,y) for y,row in enumerate(shape) for x,c in enumerate(row) if c=='#'}
    edges=set()
    for x,y in occupied:
        for neighbor,e in [((x,y-1),('h',x,y)),((x,y+1),('h',x,y+1)),((x-1,y),('v',x,y)),((x+1,y),('v',x+1,y))]:
            if neighbor not in occupied:edges.add(e)
    adj=defaultdict(set)
    for d,x,y in edges:
        a=(x,y);b=(x+1,y) if d=='h' else (x,y+1)
        adj[a].add(b);adj[b].add(a)
    assert adj and all(len(v)==2 for v in adj.values()),'witness not simple cycle'
    seen=set();q=[next(iter(adj))]
    while q:
        v=q.pop()
        if v not in seen:seen.add(v);q.extend(adj[v]-seen)
    assert len(seen)==len(adj),'witness disconnected'
    clues=[sum(e in edges for e in [('h',x,y),('v',x+1,y),('h',x,y+1),('v',x,y)]) for y in range(H) for x in range(W)]
    return clues, sorted(f'{d}{x},{y}' for d,x,y in edges)
def p21(page):
    designs=page.evaluate('RAW.map(r=>r.shape)')
    assert len(designs)==5
    counts=[]
    for i,shape in enumerate(designs):
        clues,edges=loop_boundary(shape)
        page.locator('#levels button').nth(i).click()
        assert list(map(int,page.locator('.clue').all_inner_texts()))==clues
        if i==0:
            e=page.locator('.edge').first
            e.click();assert e.get_attribute('aria-pressed')=='true'
            e.click();assert e.get_attribute('aria-pressed')=='false' and 'off' in e.get_attribute('class')
            page.locator('#undo').click();assert e.get_attribute('aria-pressed')=='true'
            page.locator('#reset').click();assert '还没有' in page.locator('#status').inner_text()
            page.locator('#hint').click();assert page.locator('.edge.hint').count()==1
        # Exercise the installed event handlers, not author solution/evaluator:
        # each selected boundary edge determined above is clicked on actual DOM.
        page.evaluate('(es)=>{for(let e of es){document.querySelector("[data-edge=\'"+e+"\']").click()}}',edges)
        assert '单条闭环' in page.locator('#status').inner_text(),page.locator('#status').inner_text()
        assert page.locator('.edge.on').count()==len(edges)
        counts.append(len(edges))
        page.locator('#undo').click();assert 'win' not in (page.locator('#status').get_attribute('class') or '').split()
    return dict(levels=len(counts),legal_edge_counts=counts)
D={'U':(0,-1),'D':(0,1),'L':(-1,0),'R':(1,0)}
def sokoban_oracle(rows):
    H=len(rows);W=len(rows[0]);assert all(len(r)==W for r in rows)
    walls=set();targets=set();boxes=[];players=[]
    for y,row in enumerate(rows):
        for x,c in enumerate(row):
            k=(x,y)
            if c=='#':walls.add(k)
            if c=='.':targets.add(k)
            if c=='$':boxes.append(k)
            if c=='@':players.append(k)
    assert len(players)==1 and len(boxes)==len(targets)
    start=(players[0],tuple(sorted(boxes)))
    def floor(k):return k not in walls and 0<=k[0]<W and 0<=k[1]<H
    queue=deque([(start,'',0)]);seen={start}
    while queue:
        (p,b),route,pushes=queue.popleft()
        if set(b)==targets:return route,pushes
        for d,(dx,dy) in D.items():
            a=(p[0]+dx,p[1]+dy)
            if not floor(a):continue
            new=list(b);push=0
            if a in b:
                c=(a[0]+dx,a[1]+dy)
                if not floor(c) or c in b:continue
                new[new.index(a)]=c;push=1
            nxt=(a,tuple(sorted(new)))
            if nxt not in seen:
                seen.add(nxt);queue.append((nxt,route+d,pushes+push))
    raise AssertionError('independent BFS: unsolvable')
def p22(page):
    designs=page.evaluate('DESIGNS.map(r=>r.map)')
    assert len(designs)==5
    lengths=[];pushes=[]
    for i,board in enumerate(designs):
        route,push=sokoban_oracle(board)
        page.locator('#levels button').nth(i).click()
        page.locator('#hint').click()
        status=page.locator('#status').inner_text()
        assert f'剩 {len(route)} 步' in status,status
        for d in route:
            # Actual browser button event for each legal move.
            page.locator(f'[data-dir="{d}"]').click(timeout=10000)
        assert '全部箱子落位' in page.locator('#status').inner_text()
        assert int(page.locator('#moves').inner_text())==len(route)
        assert int(page.locator('#pushes').inner_text())==push
        page.locator('#undo').click()
        assert int(page.locator('#moves').inner_text())==len(route)-1
        lengths.append(len(route));pushes.append(push)
    return dict(levels=len(lengths),shortest_steps=lengths,push_counts=pushes)
def generate(seed,count,order):
    items=[]
    for i in range(1,count+1):
        seed=(1664525*seed+1013904223)&0xffffffff
        w=12+(seed*70)//2**32
        seed=(1664525*seed+1013904223)&0xffffffff
        h=10+(seed*58)//2**32
        items.append((i,w,h))
    if order=='area':items.sort(key=lambda t:(-t[1]*t[2],t[0]))
    if order=='height':items.sort(key=lambda t:(-t[2],t[0]))
    return items
def packing_oracle(items,method):
    area,count=0,0
    if method=='shelf':
        rows=[];total_h=0
        for _,w,h in items:
            idx=next((i for i,(x,row_h) in enumerate(rows) if h<=row_h and x+w<=240),None)
            if idx is None:
                if total_h+h>160:continue
                idx=len(rows);rows.append([0,h]);total_h+=h
            rows[idx][0]+=w;area+=w*h;count+=1
    else:
        free=[(240,160)]
        for _,w,h in items:
            candidates=[((min(fw-w,fh-h),max(fw-w,fh-h),fw*fh-w*h),i) for i,(fw,fh) in enumerate(free) if fw>=w and fh>=h]
            if not candidates:continue
            _,i=min(candidates)
            fw,fh=free.pop(i);rw=fw-w;rh=fh-h
            divisions=[(rw,fh),(w,rh)] if rw>rh else [(rw,h),(fw,rh)]
            free.extend((a,b) for a,b in divisions if a>0 and b>0)
            area+=w*h;count+=1
    return area,count
def validate_layout(rows,items):
    original={i:(w,h) for i,w,h in items}
    metrics={}
    for method in ('shelf','short'):
        rs=[r for r in rows if r['method']==method]
        assert len(rs)==len(items) and {int(r['id']) for r in rs}==set(original)
        grid=set();count=0
        for r in rs:
            i=int(r['id']);w=int(r['width']);h=int(r['height'])
            assert (w,h)==original[i]
            if int(r['placed'])==0:assert r['x']==r['y']=='';continue
            x,y=int(r['x']),int(r['y']);assert 0<=x and 0<=y and x+w<=240 and y+h<=160
            cells={(a,b) for a in range(x,x+w) for b in range(y,y+h)}
            assert not grid&cells,f'overlap: {method} item {i}'
            grid|=cells;count+=1
        metrics[method]=(len(grid),count)
        assert metrics[method]==packing_oracle(items,method),(method,metrics[method],packing_oracle(items,method))
    return metrics
def p23(page):
    fill(page,{'seed':21,'count':24});page.locator('#order').select_option('area');page.locator('#run').click()
    items=generate(21,24,'area')
    rows=download(page,'#csv')
    metrics=validate_layout(rows,items)
    page.locator('#bench').click()
    exp=download(page,'#exportExperiment')
    assert len(exp)==60
    win=lose=tie=0
    for i,r in enumerate(exp):
        seed=(21+i)&0xffffffff
        assert int(r['seed'])==seed
        items=generate(seed,24,'area')
        a=packing_oracle(items,'shelf');b=packing_oracle(items,'short')
        assert (int(r['shelfArea']),int(r['shelfCount']))==a
        assert (int(r['shortArea']),int(r['shortCount']))==b
        assert r['valid']=='true'
        if b[0]>a[0]:win+=1
        elif b[0]<a[0]:lose+=1
        else:tie+=1
    assert win+lose+tie==60
    assert f'面积胜 {win}、负 {lose}、平 {tie}' in page.locator('#summary').inner_text()
    if not page.locator('#loadWitness').is_disabled():
        page.locator('#loadWitness').click()
        s=int(page.locator('#seed').input_value())
        validate_layout(download(page,'#csv'),generate(s,24,'area'))
    # Other sort orders and a seed at wrap boundary.
    fill(page,{'seed':4294967295,'count':12});page.locator('#order').select_option('height')
    assert page.locator('#csv').is_disabled()
    page.locator('#run').click()
    validate_layout(download(page,'#csv'),generate(4294967295,12,'height'))
    page.locator('#count').fill('61');page.locator('#run').click();assert page.locator('#csv').is_disabled()
    page.locator('#count').fill('12');page.locator('#run').click()
    return dict(layout=metrics,benchmark_runs=60,short_area_wins=win,losses=lose,ties=tie)
def download_bytes(page,selector):
    with page.expect_download() as pending:page.locator(selector).click()
    with tempfile.TemporaryDirectory() as d:
        f=Path(d)/'image';pending.value.save_as(f)
        return f.read_bytes()
def p24(page):
    from collections import Counter
    from xml.etree import ElementTree as ET
    from PIL import Image
    # Direct hand oracle for a plane and both asymptotic saddle pair choices.
    plane=page.evaluate("extract([[0,1,2],[0,1,2]],0.5)")
    assert plane==[[[.5,0],[.5,1]]],plane
    def pairs(v):
        return {frozenset(tuple(round(c,5) for c in p) for p in q) for q in v}
    a=page.evaluate("extract([[1,0],[0,1]],0.4)")
    b=page.evaluate("extract([[1,0],[0,1]],0.6)")
    assert pairs(a)=={frozenset(((.6,0),(1,.4))),frozenset(((.4,1),(0,.6)))},a
    assert pairs(b)=={frozenset(((.4,0),(0,.4))),frozenset(((1,.6),(.6,1)))},b
    # Browser export tested independently for count, every interpolated endpoint,
    # and XML safety. Field values come from active effective configuration.
    original=download_bytes(page,'#exportSVG')
    assert original==download_bytes(page,'#exportSVG'),'SVG not deterministic'
    xml=ET.fromstring(original);assert xml.tag.endswith('svg') and xml.attrib['viewBox']=='0 0 800 680'
    assert not any(e.tag.endswith(('script','foreignObject','image')) for e in xml.iter())
    paths=[e.attrib['d'] for e in xml.iter() if e.tag.endswith('path') and e.attrib.get('stroke-linecap')=='round']
    field=page.evaluate('result.field')
    H=len(field)-1;W=len(field[0])-1
    assert (W,H)==(88,72) and len(paths)==int(page.locator('#levels').input_value())
    def xy(x,y):return (round((48+x/W*704)*100),round((42+y/H*568)*100))
    total=0
    for lev,pd in enumerate(paths,1):
        t=lev/(len(paths)+1);expected=Counter();observed=Counter()
        for y in range(H):
            for x in range(W):
                for u,v in [((x,y),(x+1,y)),((x+1,y),(x+1,y+1)),((x+1,y+1),(x,y+1)),((x,y+1),(x,y))]:
                    z1=field[u[1]][u[0]];z2=field[v[1]][v[0]]
                    if (z1>=t)==(z2>=t):continue
                    f=(t-z1)/(z2-z1)
                    expected[xy(u[0]+f*(v[0]-u[0]),u[1]+f*(v[1]-u[1]))]+=1
        parts=re.findall(r'M([-+0-9.]+) ([-+0-9.]+)L([-+0-9.]+) ([-+0-9.]+)',pd)
        for x1,y1,x2,y2 in parts:
            for xx,yy in [(float(x1),float(y1)),(float(x2),float(y2))]:
                assert 48<=xx<=752 and 42<=yy<=610
                observed[round(xx*100),round(yy*100)]+=1
        total+=len(parts)
        assert len(parts)*2==sum(expected.values())
        # Rounding differences at exactly half-centipixel may cause differences
        # of one unit; verify every mismatch remains within one centipixel.
        if observed!=expected:
            missing=expected-observed;extra=observed-expected
            assert sum(missing.values())==sum(extra.values())
            for pt,n in missing.items():
                x,y=pt
                assert sum(extra.get((x+dx,y+dy),0) for dx,dy in [(1,0),(-1,0),(0,1),(0,-1)])>=n,(lev,pt,n)
    assert str(total) in page.locator('#meta').inner_text()
    png=download_bytes(page,'#exportPNG');im=Image.open(io.BytesIO(png))
    im.load();assert im.size==(1600,1360)
    assert len(im.convert('RGB').resize((80,68)).getcolors(maxcolors=100000))>10
    page.locator('#palette').select_option('night')
    changed=download_bytes(page,'#exportSVG')
    assert changed!=original
    changedxml=ET.fromstring(changed)
    changedpaths=[e.attrib['d'] for e in changedxml.iter() if e.tag.endswith('path') and e.attrib.get('stroke-linecap')=='round']
    assert changedpaths==paths,'palette changed geometry'
    page.locator('#seed').fill('-1');page.locator('#exportSVG').blur();page.wait_for_timeout(50)
    assert page.locator('#exportSVG').is_disabled() and page.locator('#exportPNG').is_disabled()
    page.locator('#seed').fill('1027');page.wait_for_timeout(100)
    return dict(contour_levels=len(paths),segments=total,svg_bytes=len(original),png_pixels=im.size)
checks={'P17':p17,'P18':p18,'P19':p19,'P20':p20,'P21':p21,'P22':p22,'P23':p23,'P24':p24}
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.environ.get('CHROME_BIN'))
    for project in opt.project:
        page=browser.new_page(offline=True,viewport={'width':1024,'height':900})
        page.set_default_timeout(15000)
        errors=[];requests=[]
        page.on('pageerror',lambda e:errors.append(str(e)))
        page.on('request',lambda r:requests.append(r.url))
        try:
            url=(root/projects[project]/'index.html').as_uri()
            page.goto(url)
            result=checks[project](page)
            widths(page)
            assert not errors,errors
            assert all(x.startswith('file:') or x.startswith('blob:') for x in requests),requests
            if opt.screens:
                opt.screens.mkdir(parents=True,exist_ok=True)
                page.set_viewport_size({'width':390,'height':900})
                page.screenshot(path=opt.screens/(project+'.png'),full_page=True)
            results.append(dict(project=project,pass_=True,result=result,offline=True,mobile=True))
        except Exception as e:
            results.append(dict(project=project,pass_=False,detail=repr(e),trace=traceback.format_exc(limit=5),pageerrors=errors))
        finally:page.close()
    browser.close()
for r in results:print(json.dumps(r,ensure_ascii=False))
sys.exit(any(not r['pass_'] for r in results))

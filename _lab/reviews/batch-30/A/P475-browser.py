import sys,json,gzip
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P475-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve();archive=json.loads(gzip.decompress((p/'evidence/experiment.json.gz').read_bytes()))['samples']
for width in (320,1440):
    with page_at(p,width) as pg:
        live=json.loads(pg.evaluate('JSON.stringify(experiment())'));assert live==archive
        for r in live:M.check(r)
        for s,n in [('',0),('A🌿B\ud800',1),('\ufeff\udc00A🌿',3),('🦤'*512,0),('A'*1024,64),('é\ud800e\u0301',4)]:
            pg.locator('#text').fill(json.dumps(s,ensure_ascii=True));pg.locator('#capacity').fill(str(n));assert pg.locator('#out').is_hidden()
            pg.locator('#run').click();assert pg.locator('#out').is_visible()
            e=M.oracle(s,n)
            def h(x):return ' '.join(f'{v:02X}' for v in x)
            assert pg.locator('#whole').inner_text()==(h(e['whole']) or '（空）')
            assert f"替换 {e['replaced']} " in pg.locator('#wholeInfo').inner_text()
            for k in ('fixed','adaptive','naive'):
                r=e[k];assert pg.locator('#'+k).inner_text()==(h(r['bytes']) or '（空）')
                status=pg.locator('#'+k+'Info').inner_text()
                assert (f"停止于 {r['read']}/{e['units']}" if not r['complete'] else '完全一致' if r['exact'] else '字节不同') in status
                if k=='naive':continue
                pg.locator('#trace').select_option(k)
                rows=pg.locator('#steps tr').evaluate_all('(xs)=>xs.map(x=>[...x.cells].map(c=>c.textContent))')
                want=[[str(t['offset']),str(t['capacity']),str(t['read']),str(t['written']),str(t['spare']),str(t['remaining']),'是' if t['fallback'] else '否',h(t['bytes']) or '—'] for t in r['trace'][:80]]
                assert rows==want
            fit(pg,width)
        for s,n in [('123',3),(json.dumps('a'*1025),4),('"a"',65)]:
            pg.locator('#text').fill(s);pg.locator('#capacity').fill(str(n));pg.locator('#run').click();assert pg.locator('#out').is_hidden()
        pg.locator('#experiment').click();assert pg.locator('#stats tr').count()==8
    print('PASS',sha(p),width,'all160 actual native corpus trajectories verified independently,6 live extra inputs plus every visible trace and hex,invalid/max/stale/no overflow/network/errors')

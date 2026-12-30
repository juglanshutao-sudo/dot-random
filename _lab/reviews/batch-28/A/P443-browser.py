import sys,json
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P443-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
for w in (320,1440):
    with page_at(p,w) as pg:
        for a in [[['']],[['','a,b','x\r\ny','😃'],['"','雪','\n','x']],[['😃'*250]],[['a'*500]*8]*200]:
            pg.locator('#data').fill(json.dumps(a,ensure_ascii=False));assert pg.locator('#out').is_hidden()
            pg.locator('#compare').click();assert pg.locator('#out').is_visible()
            c,j,cn,jn=M.encode(a)
            assert pg.locator('#csvN').inner_text()==f'{cn} B';assert pg.locator('#jsonN').inner_text()==f'{jn} B'
            if len(c)<4000:assert pg.locator('#csv').text_content()==c
            if len(j)<4000:assert pg.locator('#json').text_content()==j
            fit(pg,w)
        for s in ['[["=SUM(A1)"]]','[["\\ud800"]]','[["a"],["b","c"]]','[]']:
            pg.locator('#data').fill(s);pg.locator('#compare').click();assert pg.locator('#out').is_hidden()
        pg.locator('#rows').fill('200');pg.locator('#cols').fill('8');pg.locator('#kind').select_option('mixed');pg.locator('#seed').fill('2147483647');pg.locator('#gen').click()
        assert json.loads(pg.locator('#data').input_value())==M.table(200,8,'mixed',2147483647)
        pg.locator('#compare').click();assert pg.locator('#out').is_visible()
        pg.locator('#experiment').click();assert pg.locator('#experimentTable tr').count()==3
        archive=M.json.loads(M.gzip.decompress((p/'evidence/experiment.json.gz').read_bytes()))['samples']
        live=pg.evaluate('experiment()')
        assert live==archive
        for r in live:M.check(r['table'],r)
    print('PASS',sha(p),w,'4 independent boundary tables, 4 invalid, max generated, archive actual native experiment + overflow/no network')

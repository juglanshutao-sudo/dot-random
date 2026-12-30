import sys,json,math,re
from pathlib import Path
from common import page_at,fit,sha
from importlib.machinery import SourceFileLoader
M=SourceFileLoader('M',str(Path(__file__).with_name('P459-independent.py'))).load_module()
p=Path(sys.argv[1]).resolve()
archive=json.loads((p/'evidence/experiment.json').read_text())['samples']
def direct(pg,locale,labels):
    t=''.join(labels);r=pg.evaluate("""([locale,t])=>{let x=new Intl.Segmenter(locale,{granularity:'sentence'});return {parts:Array.from(x.segment(t),z=>z.segment),starts:Array.from(x.segment(t),z=>z.index),resolved:x.resolvedOptions().locale}}""",[locale,t])
    assert r['starts']==[0,*M.offsets(r['parts'])] and ''.join(r['parts'])==t
    return r
def read(pg,id):
    parts=pg.locator('#'+id+' .part').evaluate_all('(xs)=>xs.map(x=>({tag:x.querySelector("small").textContent,plain:[...x.childNodes].filter(n=>n.nodeType===3).map(n=>n.textContent).join("")}))')
    n=0
    for i,p in enumerate(parts):
        end=n+M.u16(p['plain']);assert p['tag']==f'{n} → {end}'+(' · 末尾' if i==len(parts)-1 else '');n=end
    return [p['plain'] for p in parts]
def scorecheck(text,d):
    m=re.fullmatch(r'TP (\d+) / FP (\d+) / FN (\d+) · P (\S+) R (\S+) F1 (\S+)',text);assert m,text
    assert [int(x) for x in m.groups()[:3]]==[d[k] for k in ('tp','fp','fn')]
    for s,k in zip(m.groups()[3:],('precision','recall','f1')):
        if d[k] is None:assert s=='—'
        else:assert abs(float(s)-d[k])<=.00050000001
for width in (320,1440):
    with page_at(p,width) as pg:
        for i,r in enumerate(archive):
            pg.locator('#case').select_option(str(i));assert pg.locator('#out').is_visible()
            a=r['labels'];t=''.join(a);n=direct(pg,r['locale'],a);regex=M.regex_split(t)
            assert n['parts']==r['nativeParts'] and n['resolved']==r['resolved']
            assert read(pg,'truthParts')==a and read(pg,'nativeParts')==n['parts'] and read(pg,'regexParts')==regex
            scorecheck(pg.locator('#nativeScore').inner_text(),r['nativeScore']);scorecheck(pg.locator('#regexScore').inner_text(),r['regexScore'])
        for loc,a in [('en-US',['A']),('de-DE',['Satz. ','🌿 End.']),('ja-JP',['あ…','文。']),('zh-CN',['🦤'*3000]),('en-US',['x? ']*39+['x'])]:
            pg.locator('#locale').select_option(loc);pg.locator('#labels').fill(json.dumps(a,ensure_ascii=False));assert pg.locator('#out').is_hidden()
            pg.locator('#run').click();assert pg.locator('#out').is_visible()
            n=direct(pg,loc,a);r=M.regex_split(''.join(a));assert read(pg,'truthParts')==a and read(pg,'nativeParts')==n['parts'] and read(pg,'regexParts')==r
            scorecheck(pg.locator('#nativeScore').inner_text(),M.metrics(M.offsets(a),M.offsets(n['parts'])))
            scorecheck(pg.locator('#regexScore').inner_text(),M.metrics(M.offsets(a),M.offsets(r)))
            fit(pg,width)
        for inp in ['[]','[" "]','["\\ud800"]',json.dumps(['a'*6001]),json.dumps(['x']*41)]:
            pg.locator('#labels').fill(inp);pg.locator('#run').click();assert pg.locator('#out').is_hidden()
        pg.locator('#experiment').click();assert pg.locator('#stats tr').count()==10
        actual=pg.locator('#stats tr').evaluate_all('(xs)=>xs.map(x=>[...x.cells].map(c=>c.textContent))')
        for row in actual:
            loc,method=row[:2];rs=[r for r in archive if loc=='合计' or loc==r['locale']]
            k='nativeScore' if method=='Intl' else 'regexScore';s=M.calculate(*(sum(r[k][m] for r in rs) for m in ('tp','fp','fn')))
            assert list(map(int,row[2:5]))==[s[k] for k in ('tp','fp','fn')]
            for v,k in zip(row[5:],('precision','recall','f1')):assert abs(float(v)-s[k])<=.00050000001
    print('PASS',sha(p),width,'24 actual preset native Intl direct oracle, all offsets and scores; 5 extra labels/40/6000/astral; 5 invalid, exact aggregate, no errors/network/overflow')

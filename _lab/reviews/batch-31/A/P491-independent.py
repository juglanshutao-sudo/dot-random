import sys,json,gzip,hashlib,math,collections,statistics,itertools
from pathlib import Path
from common import sha
p=Path(sys.argv[1]).resolve()
def oracle(v,r):
    count=round(r['height']/v['leading']);assert abs(r['height']-count*v['leading'])<.02
    assert r['width']==v['width'];rects=r['rects'];assert {q['index'] for q in rects}=={i for i,c in enumerate(v['text']) if not c.isspace()}
    lines=collections.defaultdict(list)
    # independent top-edge line index rather than glyph-center.
    for q in rects:lines[int(q['y']//v['leading'])].append(q)
    assert set(lines)==set(range(count))
    a=[dict(left=min(q['x'] for q in lines[i]),right=max(q['x']+q['w'] for q in lines[i])) for i in range(count)]
    for q in a:q['width']=q['right']-q['left']
    w=[q['width'] for q in a]
    return dict(lines=a,count=count,mean=statistics.mean(w),variance=statistics.pvariance(w),last=w[-1],lastRatio=w[-1]/v['width'],overflow=max(0,*[-q['left'] for q in a],*[q['right']-v['width'] for q in a]))
def check(v,r):
    m=oracle(v,r)
    assert len(m['lines'])==len(r['metrics']['lines'])
    for a,b in zip(m['lines'],r['metrics']['lines']):
        assert all(abs(a[k]-b[k])<1e-8 for k in a)
    assert all(abs(m[k]-r['metrics'][k])<1e-6 for k in m if k!='lines')
    assert r['computed']==r['mode'] and r['computedFont'].replace(chr(34),'')==('Arial, sans-serif' if v['font']=='sans' else 'Times New Roman, serif')
    return m
if __name__=='__main__':
    raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment.sha256').read_text().strip()
    archive=json.loads(raw);R=archive['samples'];assert len(R)==192
    cases=sorted({(r['v']['lang'],r['v']['text']) for r in R});assert len(cases)==12
    assert len({(r['v']['text'],r['v']['width'],r['v']['font'],r['v']['size']) for r in R})==192
    agg={k:[] for k in ('wrap','balance','pretty')}
    for r in R:
        assert [z['mode'] for z in r['results']]==list(agg)
        for z in r['results']:agg[z['mode']].append(check(r['v'],z))
    for k,rows in agg.items():
        print(k,'mean variance',statistics.mean(r['variance'] for r in rows),'last ratio',statistics.mean(r['lastRatio'] for r in rows),'lines',statistics.mean(r['count'] for r in rows),'overflow',sum(r['overflow']>.5 for r in rows))
        delta=[r['variance']-b['variance'] for r,b in zip(rows,agg['wrap'])]
        print(k,'variance lower/equal/higher',sum(v<-.001 for v in delta),sum(abs(v)<=.001 for v in delta),sum(v>.001 for v in delta))
    print('PASS',sha(p),'192 archive SHA conditions,576 computed CSS layouts independently grouped by top edge, statistical variance/width/overflow')

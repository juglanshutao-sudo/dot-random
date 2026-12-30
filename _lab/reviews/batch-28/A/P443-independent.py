import sys,json,gzip,hashlib,csv,io,itertools,random
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
pools={'plain':['sample','record','value','abc','data','x','label'],'quoted':['a,b','"quote"','first\nsecond','a\r\nb','','x,y,z','""'],'mixed':['汉字','東京','🌿','café','a,b','"示例"','雪\n山','','index','a\r\nb']}
def table(rows,cols,kind,seed):
    out=[];a=pools[kind]
    for _ in range(rows):
        line=[]
        for _ in range(cols):
            seed=(seed*1664525+1013904223)%2**32
            line.append(a[seed*len(a)//2**32])
        out.append(line)
    return out
def encode(a):
    def cell(s):
        if not s or any(x in s for x in ',\r\n"'):return '"'+s.replace('"','""')+'"'
        return s
    c=''.join(','.join(map(cell,r))+'\r\n' for r in a)
    j=json.dumps(a,separators=(',',':'),ensure_ascii=False)
    return c,j,len(c.encode()),len(j.encode())
def check(a,r):
    c,j,cn,jn=encode(a)
    assert r['csv']==c and r['json']==j
    assert r['csvBytes']==cn and r['jsonBytes']==jn
    assert list(csv.reader(io.StringIO(c,newline=''),strict=True))==json.loads(j)==a
    return cn-jn
if __name__=='__main__':
    b=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(b).hexdigest()==(p/'evidence/experiment.sha256').read_text().strip()
    raw=json.loads(b);rows=raw['samples'];assert len(rows)==108
    expected=list(itertools.product(['plain','quoted','mixed'],[1,17,777],[1,10,60,200],[1,3,8]))
    assert [(r['kind'],r['seed'],r['rows'],r['cols']) for r in rows]==expected
    res={}
    for r in rows:
        a=table(r['rows'],r['cols'],r['kind'],r['seed']);assert a==r['table']
        res.setdefault(r['kind'],[]).append(check(a,r))
    extra=[[['']],[['','']],[['abc\r\n雪','"',' a '],['x\r','y\n','𠮷🌿']],[['😃'*250]],[['a'*500]*8]*200]
    rng=random.Random(4745);extra.extend([[[rng.choice(['','a','雪','\r','\n','"','a,b','ζ','🦤']) for _ in range(c)] for _ in range(r)] for c,r in ((1,7),(8,15),(5,4))])
    actual=candidate(p,'const M=require("./model.js");console.log(JSON.stringify('+json.dumps(extra)+'.map(x=>M.compare(x))))')
    for a,r in zip(extra,actual):check(a,r)
    print('PASS',sha(p),len(rows),'archive exact SHA, generator, UTF8 encoding/strict independent decode,',len(extra),'extra boundary and random tables', {k:(len(v),min(v),max(v)) for k,v in res.items()})

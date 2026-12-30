import sys,json,collections,math
from pathlib import Path
from common import sha
p=Path(sys.argv[1]).resolve()
def u16(s):return sum(2 if ord(c)>0xffff else 1 for c in s)
def offsets(a):
    out=[];n=0
    for s in a[:-1]:n+=u16(s);out.append(n)
    return out
def regex_split(s):
    mark=set('.!?。！？…');ws=set(' \t\r\n');parts=[];a=0;b=0
    while b<len(s):
        if s[b] not in mark:b+=1;continue
        while b<len(s) and s[b] in mark:b+=1
        while b<len(s) and s[b] in ws:b+=1
        if b<len(s):parts.append(s[a:b]);a=b
    parts.append(s[a:]);return parts
def metrics(t,p):
    t,p=set(t),set(p);tp=len(t&p);fp=len(p-t);fn=len(t-p)
    return calculate(tp,fp,fn)
def calculate(tp,fp,fn):
    return dict(tp=tp,fp=fp,fn=fn,precision=tp/(tp+fp) if tp+fp else None,recall=tp/(tp+fn) if tp+fn else None,f1=2*tp/(2*tp+fp+fn) if 2*tp+fp+fn else None)
def check(row):
    a=row['labels'];t=''.join(a);assert t==row['text']
    expected=offsets(a);native=offsets(row['nativeParts']);reg=regex_split(t)
    assert row['expected']==expected and row['native']==native and row['regex']==offsets(reg)
    assert row['regexParts']==reg and ''.join(row['nativeParts'])==t
    assert row['nativeScore']==metrics(expected,native) and row['regexScore']==metrics(expected,offsets(reg))
if __name__=='__main__':
    archive=json.loads((p/'evidence/experiment.json').read_text());rows=archive['samples'];assert len(rows)==24 and [r['id'] for r in rows]==list(range(1,25))
    totals=collections.defaultdict(collections.Counter)
    for r in rows:
        check(r)
        for k in ('nativeScore','regexScore'):
            for loc in (r['locale'],'ALL'):
                totals[loc,k].update({m:r[k][m] for m in ('tp','fp','fn')})
    assert totals['ALL','nativeScore']==dict(tp=24,fp=5,fn=2)
    assert totals['ALL','regexScore']==dict(tp=22,fp=13,fn=4)
    print('PASS',sha(p),'24 archived manually labelled cases, independent manual scanner + codepoint UTF16 units, exact native transcript offsets and all metrics',dict(totals),'engine',archive['browser'])

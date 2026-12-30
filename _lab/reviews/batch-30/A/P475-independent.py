import sys,json,gzip,hashlib,bisect,struct,itertools
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
def utf16(s):return s.encode('utf-16-le','surrogatepass')
def chunks(a):
    # Use Python's actual UTF16 decoder and byte boundaries, not manual scalar assembly.
    buf=[];j=0;replaced=0
    while j<len(a):
        u=int.from_bytes(a[j:j+2],'little');v=int.from_bytes(a[j+2:j+4],'little') if j+4<=len(a) else -1
        num=4 if 0xd800<=u<=0xdbff and 0xdc00<=v<=0xdfff else 2
        z=a[j:j+num].decode('utf-16-le',errors='replace')
        if num==2 and 0xd800<=u<=0xdfff:replaced+=1
        buf.append((num//2,z.encode('utf-8')));j+=num
    assert b''.join(v for _,v in buf).decode()==a.decode('utf-16-le',errors='replace')
    return buf,replaced
def oracle(s,n):
    a=utf16(s);parts,replaced=chunks(a);U=[0];B=[0]
    for u,z in parts:U.append(U[-1]+u);B.append(B[-1]+len(z))
    full=b''.join(z for u,z in parts);assert full==a.decode('utf-16-le','replace').encode()
    def wrap(b,trace,p,other=None):
        out=dict(bytes=list(b),trace=trace,read=p,complete=p==U[-1],blocked=p<U[-1],decoded=b.decode(),exact=p==U[-1] and b==full,prefix=b==full[:len(b)])
        if other is not None:out['fallbacks']=other
        return out
    result={}
    for adaptive in (False,True):
        cur=0;trace=[];payload=b'';fallback=False;fc=0
        while cur<len(parts):
            cap=4 if fallback else n
            # Largest legal scalar boundary within cap found via binary search on the cumulative byte prefix.
            end=bisect.bisect_right(B,B[cur]+cap,lo=cur)-1
            read=U[end]-U[cur];b=full[B[cur]:B[end]];spare=cap-len(b)
            trace.append(dict(offset=U[cur],capacity=cap,read=read,written=len(b),spare=spare,remaining=U[-1]-U[end],fallback=fallback,bytes=list(b),tail=[165]*spare))
            if fallback:fc+=1
            cur=end;payload+=b
            if read==0:
                if not adaptive:break
                fallback=True
            else:fallback=False
        result['adaptive' if adaptive else 'fixed']=wrap(payload,trace,U[cur],fc)
    trace=[];pos=0;payload=b''
    while n and pos<U[-1]:
        end=min(U[-1],pos+n);b=a[pos*2:end*2].decode('utf-16-le','replace').encode()
        trace.append(dict(offset=pos,read=end-pos,written=len(b),bytes=list(b)));pos=end;payload+=b
    result['naive']=wrap(payload,trace,pos)
    return dict(text=s,capacity=n,units=U[-1],replaced=replaced,whole=list(full),decoded=full.decode(),**result)
def check(r):
    expected=oracle(r['text'],r['capacity'])
    assert {k:v for k,v in r.items() if k!='label'}==expected
if __name__=='__main__':
    raw=gzip.decompress((p/'evidence/experiment.json.gz').read_bytes());assert hashlib.sha256(raw).hexdigest()==(p/'evidence/experiment.sha256').read_text().strip()
    archive=json.loads(raw);R=archive['samples'];assert len(R)==160
    for r in R:check(r)
    texts=['\ud800\udc00\udc00\ud801A','\ufeffA\x00\ud800🌿','🦤'*512,'A'*1024, '\ud800'*1024,'e\u0301☀️']
    extra=[(s,n) for s in texts for n in (0,1,3,4,7,64)]
    actual=candidate(p,'const m=require("./model.js");console.log(JSON.stringify('+json.dumps(extra)+'.map(x=>m.compare(...x))))')
    for r in actual:check(r)
    summary=[]
    for n in (0,1,2,3,4,5,8,16):
        rs=[r for r in R if r['capacity']==n]
        summary.append([n,len(rs),sum(x['fixed']['complete'] for x in rs),sum(x['adaptive']['exact'] for x in rs),sum(x['naive']['exact'] for x in rs),sum(x['adaptive']['fallbacks'] for x in rs)])
    print('PASS',sha(p),'160 exact archive and SHA, 36 boundary cases including 1024 UTF16 units; Python native UTF16 replacement + binary-searched cumulative UTF8 prefix and sentinel reconstruction, all trace fields',summary)

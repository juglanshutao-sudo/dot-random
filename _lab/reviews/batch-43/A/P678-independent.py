from common import *
from collections import deque,Counter
p=Path(sys.argv[1]).resolve();assert sha(p)=='f379e06b02576d1cd0a35f40207b3692f4aa20213c2cc1ce41c7143f740bd156'
def key(s):return tuple(s['rows']),s['turn'],s['win']
def ref(s,r,c):
    remaining={(i,j)for i,n in enumerate(s['rows'])for j in range(n)}
    if s['win'] is not None or (r,c)==(0,0) or (r,c)not in remaining:return None
    remaining={p for p in remaining if p[0]<r or p[1]<c}
    rows=[sum(i==y for i,j in remaining)for y in range(len(s['rows']))]
    return dict(rows=rows,turn=1-s['turn'],win=s['turn']if len(remaining)==1 else None)
def tests():
    cases=[];replays={};counts=[]
    for h,w in [(3,4),(4,5),(5,6)]:
        initial=dict(rows=[w]*h,turn=0,win=None);q=deque([(initial,[])]);seen={key(initial)};num=0
        while q:
            s,path=q.popleft()
            if s['win'] is not None:
                replays.setdefault(f'{h},{w}',{}).setdefault(str(s['win']),path)
            for i in range(h):
                for j in range(w):
                    n=ref(s,i,j);cases.append([s,i,j,n]);num+=n is not None
                    if n and key(n)not in seen:seen.add(key(n));q.append((n,path+[[i,j,n]]))
        counts.append((h,w,len(seen),num))
    for off in range(0,len(cases),1500):
        part=cases[off:off+1500]
        res=candidate(p,'const C=require("./core");console.log(JSON.stringify('+json.dumps(part)+'.map(([s,i,j,n])=>C.move(s,i,j))))')
        assert res==[a[3]for a in part]
    (Path(__file__).with_name('P678-replays.json')).write_text(json.dumps(replays))
    print('PASS exhaustive sizes (h,w,states,legal moves)',counts,'including',len(cases),'legal/illegal oracle comparisons')
if __name__=='__main__':tests()

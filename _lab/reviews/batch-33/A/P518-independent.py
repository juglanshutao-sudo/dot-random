import sys,json,itertools,collections,random
from pathlib import Path
from common import candidate,sha
p=Path(sys.argv[1]).resolve()
C=[(0,1),(1,0),(1,1),(1,2),(2,0),(2,1),(2,2),(3,0),(3,1),(3,2),(4,1)]
# Explicit graph edge construction by lattice horizontal/vertical and diagonals meeting odd checker parity.
E=set()
for i,j in itertools.combinations(range(11),2):
    a,b=C[i],C[j];dx=abs(a[0]-b[0]);dy=abs(a[1]-b[1])
    if (dx,dy) in ((1,0),(0,1)) or ((dx,dy)==(1,1) and sum(a)%2):E.add((i,j))
def initial():return dict(h=[0,1,3],hare=10,turn='hounds',stall=0,end=None)
def legal(s,who):
    occupied={*s['h'],s['hare']};orig=s['h'] if who=='hounds' else [s['hare']]
    return [[i,j] for i in orig for j in range(11) if tuple(sorted((i,j))) in E and j not in occupied and (who=='hare' or C[j][0]>=C[i][0])]
def outcome(s):
    if C[s['hare']][0]<min(C[i][0] for i in s['h']):return 'hare'
    if not legal(s,'hare'):return 'hounds'
    if s['stall']>=10:return 'hare'
    if s['turn']=='hounds' and not legal(s,'hounds'):return 'hare'
    return None
def moves(s):return [] if s['end'] else legal(s,s['turn'])
def apply(s,m):
    if m not in moves(s):return None
    i,j=m;h=s['h'][:];hare=s['hare'];stall=s['stall']
    if s['turn']=='hare':hare=j
    else:h=sorted((set(h)-{i})|{j});stall=stall+1 if C[i][0]==C[j][0] else 0
    q=dict(h=h,hare=hare,turn='hare' if s['turn']=='hounds' else 'hounds',stall=stall,end=None);q['end']=outcome(q);return q
def stall_path():
    q=collections.deque([(initial(),[])]);seen=set()
    while q:
        s,path=q.popleft()
        if s['end']:
            if s['end']=='hare' and s['stall']==10:return path
            continue
        k=(tuple(s['h']),s['hare'],s['turn'],s['stall'])
        if k in seen:continue
        seen.add(k)
        for m in moves(s):
            if s['turn']=='hounds' and C[m[0]][0]!=C[m[1]][0]:continue
            q.append((apply(s,m),path+[m]))
    return None
if __name__=='__main__':
    states=[]
    for h in itertools.combinations(range(11),3):
        for hare in set(range(11))-set(h):
            for turn,stall in itertools.product(('hare','hounds'),(0,9,10)):
                s=dict(h=list(h),hare=hare,turn=turn,stall=stall,end=None);s['end']=outcome(s)
                states.append(s)
    for i in range(0,len(states),128):
        data=candidate(p,'const M=require("./core.js");console.log(JSON.stringify('+json.dumps(states[i:i+128])+'.map(s=>{let a=M.moves(s);return{moves:a,outcome:M.outcome(s),next:a.map(m=>M.apply(s,m))}})))')
        for s,r in zip(states[i:i+128],data):
            assert r['moves']==moves(s) and r['outcome']==outcome(s)
            assert r['next']==[apply(s,m) for m in moves(s)]
    replay=json.loads((p/'evidence/replay.json').read_text())
    for k,row in replay.items():
        s=initial()
        for m in row['moves']:s=apply(s,m);assert s
        assert s['end']==k
    stall=stall_path()
    assert stall
    s=initial()
    for m in stall:s=apply(s,m);assert s
    assert s['end']=='hare' and s['stall']==10
    print('PASS',sha(p),len(states),'complete legal position/turn/stall combinations, every move transition and outcome, both archived endings, independent ten-stall path',stall)

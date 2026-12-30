import json, collections
rows=json.load(open('evidence/experiment.json'))
assert len(rows)==80
qtotal=0
for row in rows:
    n,T=row['n'],row['T']; s=row['seed']
    def rng():
        global s
        s=(1664525*s+1013904223)%2**32
        return s/2**32
    active={}; ops=[]; intervals=[]; answers=[]; rebuild=scan=0
    for t in range(T):
        u=int(rng()*n);v=int(rng()*n);p=rng();k=tuple(sorted((u,v)))
        if u!=v and p<.55:
            if k in active:
                start,uu,vv=active.pop(k); intervals.append(dict(l=start,u=uu,v=vv,r=t));op='-'
            else:active[k]=(t,u,v);op='+'
        else:
            op='?'
            adj=[[] for _ in range(n)]
            for start,a,b in active.values():
                adj[a].append(b);adj[b].append(a);rebuild+=1
            # independent transitive closure via DFS
            seen={u};stack=[u]
            while stack:
                for z in adj[stack.pop()]:
                    if z not in seen:seen.add(z);stack.append(z)
            answers.append(dict(t=t,u=u,v=v,connected=v in seen))
            # exact BFS scan counter
            seen={u};q=collections.deque([u])
            while q:
                x=q.popleft()
                if x==v:break
                for z in adj[x]:
                    scan+=1
                    if z not in seen:seen.add(z);q.append(z)
        ops.append(dict(op=op,u=u,v=v))
    intervals.extend(dict(l=l,u=u,v=v,r=T) for l,u,v in active.values())
    assert ops==row['ops'] and answers==row['offline']['answers']==row['bfs']['answers']
    assert intervals==row['offline']['intervals']
    assert rebuild==row['bfs']['rebuildEdges'] and scan==row['bfs']['scan']
    # interval canonical cover without rollback; compute rank increment of fresh graph on each segment
    a=su=0
    def walk(l,r,carried):
        global a,su
        whole=[i for i in intervals if i['l']<=l and r<=i['r']]
        new=[i for i in whole if i not in carried]
        def rank(es):
            groups=[{i} for i in range(n)]
            for i in es:
                u,v=i['u'],i['v'];i1=next(g for g in groups if u in g);i2=next(g for g in groups if v in g)
                if i1 is not i2:groups.remove(i2);i1.update(i2)
            return n-len(groups)
        a+=len(new);su+=rank(whole)-rank(carried)
        if r-l>1:
            m=(l+r)//2;walk(l,m,whole);walk(m,r,whole)
    walk(0,T,[])
    assert (a,su,su)==tuple(row['offline'][k] for k in ['attempts','success','restored'])
    qtotal+=len(answers)
print('PASS all 80 exact generated operation traces, independently DFS connectivity, fresh graph rank per segment, BFS counters; queries',qtotal)

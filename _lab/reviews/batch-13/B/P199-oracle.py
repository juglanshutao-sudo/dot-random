import json,csv,numpy as np
rows=json.load(open('evidence/experiment.json'))
assert len(rows)==40
q=np.array([(x+1,y+1) for x in range(0,120,2) for y in range(0,120,2)])
def area2(p):
    a=np.array(p,dtype=np.int64);b=np.roll(a,-1,axis=0)
    return int(np.sum(a[:,0]*b[:,1]-a[:,1]*b[:,0]))
def winding(p):
    # independent signed winding via oriented upward/downward transitions, exact integer
    poly=np.array(p,dtype=np.int64)*4
    cnt=np.zeros(len(q),dtype=np.int64);on=np.zeros(len(q),dtype=bool)
    for a,b in zip(poly,np.roll(poly,-1,axis=0)):
        d=b-a;v=q-a;cross=d[0]*v[:,1]-d[1]*v[:,0]
        on |= (cross==0)&np.all((q>=np.minimum(a,b))&(q<=np.maximum(a,b)),axis=1)
        cnt += ((a[1]<=q[:,1])&(q[:,1]<b[1])&(cross>0))
        cnt -= ((b[1]<=q[:,1])&(q[:,1]<a[1])&(cross<0))
    return on,cnt!=0
def assess(p,tri,other):
    areas=[area2(t) for t in tri]
    edge,pIn=winding(p);c=np.zeros(len(q),dtype=np.int64)
    for t in tri:
        on,inside=winding(t);edge|=on;c+=inside
    for t in other: edge|=winding(t)[0]
    ok=~edge
    return dict(n=len(tri),area2=sum(map(abs,areas)),signed2=sum(areas),nonpositive=sum(a<=0 for a in areas),zero=areas.count(0),
      inside=int(sum(ok&pIn)),gap=int(sum(ok&pIn&(c==0))),overlap=int(sum(ok&pIn&(c>1))),outside=int(sum(ok&~pIn&(c>0))),skipped=int(sum(edge)),sampled=int(sum(ok)))
csvrows=list(csv.DictReader(open('evidence/experiment.csv')))
assert len(csvrows)==40
for r,c in zip(rows,csvrows):
    p=r['p'];a=abs(area2(p)); assert a==r['area2']==int(c['polygon_area2'])
    for key,t in [('ear',r['e']),('fan',r['f'])]:
        assert len(t)==len(p)-2 and all(v in p for tri in t for v in tri)
        metric=assess(p,t,r["f" if key=="ear" else "e"]);assert metric==r[key],(r['id'],key,metric,r[key])
        assert all(int(c[key+'_'+k])==v for k,v in metric.items())
        if key=='ear':assert metric['area2']==a and not(metric['nonpositive'] or metric['gap'] or metric['overlap'] or metric['outside'])
print('PASS 40 polygons, all 80 triangle coverage arrays/144000 sample locations per method independently signed winding and areas, exact JSON/CSV values')

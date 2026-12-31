import json
def check(r):
 free=r['w']-60;mincontent=r['intrinsic']if r['min']=='auto'and r['overflow']in('visible','clip')else 0
 ex=max(free,mincontent);assert abs(r['actual']-ex)<.04 and abs(r['expected']-ex)<.04
if __name__=='__main__':
 a=json.load(open('evidence/geometry.json'))['cases'];assert len(a)==144
 for c in a:check(c['actual'])
 print('PASS 144 archive flex native geometries, independent available main-axis width & automatic min-content clamp for non-scrollable overflow')

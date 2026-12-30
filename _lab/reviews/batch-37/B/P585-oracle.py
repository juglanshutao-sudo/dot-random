import json,math
def check(q):
 n,a,b=q['n'],q['a'],q['b'];W,H=q['box'];col=(W-(n-1)*12)/n
 assert W==240 and len(q['items'])==a+b+1 and all(len(x['rects'])==1 for x in q['items'])
 h=q['items'][a]['rects'][0];assert h[3]==32
 if q['id']=='all':
  top=math.ceil(a/n)*24;assert h==[0,top,240,32] and H==top+32+math.ceil(b/n)*24
  assert all(x['rects'][0][1]+24<=top for x in q['items'][:a])
  assert all(x['rects'][0][1]>=top+32 for x in q['items'][a+1:])
 else:assert abs(h[2]-col)<.06
 for t in q['items'][:a]+q['items'][a+1:]:
  x,y,w,h=t['rects'][0];assert abs(w-col)<.06 and h==24 and min(abs(x-i*(col+12))for i in range(n))<.08
if __name__=='__main__':
 r=json.load(open('evidence/geometry.json'))['cases']
 for q in r:check(q['actual'])
 print('PASS',len(r),'archived native column placements, independently balanced segments and column origins')

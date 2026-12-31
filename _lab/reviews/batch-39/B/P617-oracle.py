import json
def place(n,s,dense):
 grid=[[False]*n for _ in s];prev=(0,0);out=[]
 for span in s:
  for row in range(len(s)):
   found=False
   for c in range(n-span+1):
    if not dense and (row,c)<prev:continue
    if not any(grid[row][c:c+span]):
     grid[row][c:c+span]=[True]*span;prev=(row,c);out.append(prev);found=True;break
   if found:break
 return out
def check(a):
 n=a['n'];s=a['s'];d=a['id']=='dense';v=place(n,s,d)
 assert [(x['row'],x['col'])for x in a['items']]==v and a['dom']==list(range(1,len(s)+1))
 assert a['visual']==sorted(a['dom'],key=lambda j:v[j-1])
if __name__=='__main__':
 r=json.load(open('evidence/geometry.json'))
 for q in r['cases']:check(q['actual'])
 for q in r['tabs']:assert q['seen']==[q['mode']+str(i)for i in range(1,7)]
 print('PASS',len(r['cases']),'archived native placements via independent occupancy matrix and visual order;',len(r['tabs']),'actual Tab traces')

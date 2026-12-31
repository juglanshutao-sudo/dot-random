def heap_sim(ops,d):
 """Hole-based separate model, key comparisons only."""
 a=[];rows=[];out=[];total=ins=ext=0
 for q in ops:
  cmp=0;v=None
  if q['op']=='in':
   key=q['key'];i=len(a);a.append(key)
   while i>0:
    par=(i-1)//d;cmp+=1
    if a[par]<=key:break
    a[i]=a[par];i=par
   a[i]=key;ins+=cmp
  else:
   v=a[0];out.append(v);key=a.pop()
   if a:
    i=0
    while i*d+1<len(a):
     children=list(range(i*d+1,min(i*d+d+1,len(a))));j=min(children,key=lambda v:a[v]);cmp+=len(children)
     if a[j]>=key:break
     a[i]=a[j];i=j
    a[i]=key
   ext+=cmp
  total+=cmp;rows.append(dict(key=q.get('key'),op=q['op'],value=v,cmp=cmp,total=total,size=len(a)))
  assert all(a[(i-1)//d]<=a[i] for i in range(1,len(a)))
 return dict(rows=rows,out=out,ins=ins,ext=ext,total=total)

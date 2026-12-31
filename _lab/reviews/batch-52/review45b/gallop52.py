import bisect
def gallop_counts(a,b):
 s,l=sorted([a,b],key=len);pos=0;counts=[]
 for x in s:
  if pos>=len(l):break
  count=1;start=pos
  if l[pos]==x:pos+=1;found=True
  elif l[pos]>x:found=False
  else:
   target=bisect.bisect_left(l,x,pos+1);step=1;lo=pos+1
   # derive number of probes independently from interval endpoints and target insertion rank.
   while pos+step<len(l):
    count+=1
    if pos+step>=target:break
    lo=pos+step+1;step*=2
   hi=min(len(l),pos+step)
   while lo<hi:
    mid=(lo+hi)//2;count+=1
    if mid<target:lo=mid+1
    else:hi=mid
   pos=target;found=pos<len(l) and l[pos]==x
   if pos<len(l):count+=1
   if found:pos+=1
  counts.append(dict(x=x,start=start,end=pos,found=found,cmp=count))
 return counts

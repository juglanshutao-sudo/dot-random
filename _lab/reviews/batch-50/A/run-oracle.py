def replacement(data,M):
 # Reference via two unsorted pools and direct min index (not priority queue).
 active=list(data[:M]);frozen=[];tail=iter(data[M:]);runs=[];current=[]
 while active:
  v=min(active);active.remove(v);current.append(v)
  try:x=next(tail)
  except StopIteration:pass
  else:
   (active if x>=v else frozen).append(x)
  if not active:
   runs.append(current);current=[];active,frozen=frozen,[]
 return runs
def fixed(data,M):return [sorted(data[i:i+M]) for i in range(0,len(data),M)]

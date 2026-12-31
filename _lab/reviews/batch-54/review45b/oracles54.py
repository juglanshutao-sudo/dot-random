import itertools,math,functools,collections
def seam_brute(E):
 h,w=len(E),len(E[0]);best=math.inf;paths=[]
 def rec(p,s):
  nonlocal best,paths
  if len(p)==h:
   if s<best:best=s;paths=[p]
   elif s==best:paths.append(p)
   return
  for i in range(w) if not p else range(max(p[-1]-1,0),min(p[-1]+2,w)):
   rec(p+[i],s+E[len(p)][i])
 rec([],0)
 return best,paths
def seam_dp(E):
 h,w=len(E),len(E[0])
 @functools.lru_cache(None)
 def step(r,c):
  if r==h-1:return E[r][c]
  return E[r][c]+min(step(r+1,x) for x in range(max(c-1,0),min(c+2,w)))
 return min(step(0,c) for c in range(w))
def utf8prefix(a,b):
 a=a.encode('utf-8');b=b.encode('utf-8');i=0
 while i<min(len(a),len(b)) and a[i]==b[i]:i+=1
 return i
def finite_well(z0):
 # Continuous quantization phase: z + arcsin(z/z0)=j*pi/2, parity alternate.
 from scipy.optimize import brentq
 roots=[]
 for j in range(1,int(2*z0/math.pi)+3):
  t=j*math.pi/2
  if t>=z0+math.pi/2:break
  z=brentq(lambda x:x+math.asin(min(1,x/z0))-t,0,z0,xtol=1e-13)
  roots.append((z,'even' if j%2 else 'odd'))
 return roots
def lis_brute(a):
 out=[i for k in range(1,len(a)+1) for i in itertools.combinations(range(len(a)),k) if all(a[x]<a[y] for x,y in zip(i,i[1:]))]
 if not out:return 0,0,[]
 best=max(map(len,out));witnesses=[x for x in out if len(x)==best]
 return best,len(witnesses),witnesses
def ap_brute(a):
 out=[z for k in range(1,len(a)+1) for z in itertools.combinations(range(len(a)),k) if len(z)<=2 or len({a[j]-a[i] for i,j in zip(z,z[1:])})==1]
 return max(map(len,out),default=0)
def independent_k(n,edge,w,k):
 valid=[(sum(w[i] for i in s),s) for s in itertools.combinations(range(n),k) if all(not(u in s and v in s) for u,v in edge)]
 return max(valid,default=(None,[]))[0]

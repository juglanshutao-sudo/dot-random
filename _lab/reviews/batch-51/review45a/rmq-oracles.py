import math
def linear(a,l,r):
 # Inclusive bounds, min tie first index
 return min(range(l,r+1),key=lambda j:(a[j],j))
def sparse(a):
 levels=[list(range(len(a)))]
 k=1
 while (1<<k)<=len(a):
  half=1<<(k-1);prior=levels[-1];levels.append([min((prior[j],prior[j+half]),key=lambda i:(a[i],i)) for j in range(len(a)-(1<<k)+1)]);k+=1
 return levels
def sparse_query(a,T,l,r):
 j=(r-l+1).bit_length()-1;return min([T[j][l],T[j][r-(1<<j)+1]],key=lambda i:(a[i],i))

from pathlib import Path
import sys,json,math
from decimal import Decimal as D,getcontext
getcontext().prec=45
p=Path(sys.argv[1]);data=json.loads((p/'evidence/experiment.json').read_text());rows=data['rows']
assert len(rows)==2592
coeff={'linear':[0,1],'cubic':[0,0,3,-2],'quintic':[0,0,0,10,-15,6]}
def evaluate(c,x):return sum(D(a)*x**j if j else D(a) for j,a in enumerate(c))
def derivative(c,n):return [math.prod(range(j-n+1,j+1))*c[j] for j in range(n,len(c))]
def lattice(seed):
 v=seed;g=[]
 for j in range(5):
  grid=[]
  for i in range(5):
   v=(1664525*v+1013904223)%(2**32);grid.append(D(v)/D(2**32))
  g.append(grid)
 return g
maxerr=[0.,0.];totals={}
for r in rows:
 g=lattice(r['seed']);c=coeff[r['mode']];v=evaluate(c,D(str(r['t'])));k=r['k'];j=r['j'];h=D(str(r['h']))
 if r['axis']=='y':g=list(map(list,zip(*g)))
 a,b,z=[g[j][i]*(1-v)+g[j+1][i]*v for i in (k-1,k,k+1)]
 l1=(b-a)*evaluate(derivative(c,1),D(1));r1=(z-b)*evaluate(derivative(c,1),D(0))
 l2=(b-a)*evaluate(derivative(c,2),D(1));r2=(z-b)*evaluate(derivative(c,2),D(0))
 # Construct one-dimensional left and right polynomials independently along the seam.
 L=lambda h:a+(b-a)*evaluate(c,D(1)-h)
 R=lambda h:b+(z-b)*evaluate(c,h)
 fl1=(3*b-4*L(h)+L(2*h))/(2*h);fr1=(-3*b+4*R(h)-R(2*h))/(2*h)
 fl2=(2*b-5*L(h)+4*L(2*h)-L(3*h))/(h*h);fr2=(2*b-5*R(h)+4*R(2*h)-R(3*h))/(h*h)
 vals={'l1':l1,'r1':r1,'l2':l2,'r2':r2,'jump1':abs(r1-l1),'jump2':abs(r2-l2),'fdL1':fl1,'fdR1':fr1,'fdL2':fl2,'fdR2':fr2,'fdJump1':abs(fr1-fl1),'fdJump2':abs(fr2-fl2)}
 for key,val in vals.items():
  e=abs(float(val)-r[key]);i=int(key.startswith('fd'));maxerr[i]=max(e,maxerr[i]);assert e<(1e-8 if i else 2e-13),(r,key,e)
 a=totals.setdefault(r['mode'],[0,0.,0.]);a[0]+=1;a[1]=max(a[1],float(abs(r1-l1)));a[2]=max(a[2],float(abs(r2-l2)))
print('2592 independent exact polynomial one-side derivatives and decimal stencil checks; max analytic/fd discrepancy',maxerr,'max jumps',totals)

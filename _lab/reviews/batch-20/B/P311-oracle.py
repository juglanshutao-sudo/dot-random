import json,csv,math,numpy as np
rows=json.load(open('evidence/raw.json'));cs=list(csv.DictReader(open('evidence/experiment.csv')));assert len(rows)==len(cs)==24
maxerr=0
for r,c in zip(rows,cs):
 kind,f,p,S,D=[r[k] for k in ['kind','f','p','src','dst']]
 def grid(n):
  edge=np.arange(n+1)/n
  if kind=='constant':return np.full((n,n),.37)
  def avg1(phase):
   if kind=='sine':F=-np.cos(2*np.pi*(edge*f+phase))/(2*np.pi*f)
   else:
    # integral of alternating +/-1 square wave: triangle primitive of period2
    z=(edge*f+phase)%2
    F=np.minimum(z,2-z)/f
   return np.diff(F)*n
  return .5+.5*np.outer(avg1(p+.13),avg1(p))
 source=grid(S);truth=grid(D)
 for a,k in [(source,'source'),(truth,'truth')]:
  e=np.max(abs(a.ravel()-r[k]));maxerr=max(maxerr,float(e));assert e<1e-12
 # independent separable overlap matrices, normalized by destination width in source cells
 L=np.arange(D)*S/D;R=np.arange(1,D+1)*S/D;j=np.arange(S)
 W=np.maximum(0,np.minimum(R[:,None],j+1)-np.maximum(L[:,None],j))/(S/D)
 area=W@source@W.T
 ix=np.minimum(S-1,((np.arange(D)+.5)*S/D).astype(int));near=source[np.ix_(ix,ix)]
 for a,k,m in [(area,'area','areaMSE'),(near,'nearest','nearestMSE')]:
  e=np.max(abs(a.ravel()-r[k]));maxerr=max(maxerr,float(e));assert e<1e-12
  mse=np.mean((a-truth)**2);assert abs(mse-r[m])<1e-12 and abs(float(c[m])-r[m])<=5.1e-13
print('PASS 24 configurations independent analytic stripe triangle integral/sine antiderivative and overlap matrix resample, full pixel and MSE max delta',maxerr)

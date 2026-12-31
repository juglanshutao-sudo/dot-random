import numpy as np
from scipy.sparse import lil_matrix
from scipy.sparse.linalg import spsolve
def laplace_dirichlet(grid,hx,hy):
 """Grid with all four boundary nodes prescribed. Solve Kronecker Laplacian via explicit sparse linear equations."""
 a=grid.copy().astype(float);ny,nx=a.shape
 mat=lil_matrix(((nx-2)*(ny-2),(nx-2)*(ny-2)));rhs=np.zeros(mat.shape[0])
 idx=lambda x,y:(y-1)*(nx-2)+(x-1)
 for y in range(1,ny-1):
  for x in range(1,nx-1):
   i=idx(x,y);mat[i,i]=-2/hx**2-2/hy**2
   for xx,yy,c in [(x-1,y,1/hx**2),(x+1,y,1/hx**2),(x,y-1,1/hy**2),(x,y+1,1/hy**2)]:
    if xx in (0,nx-1) or yy in (0,ny-1):rhs[i]-=c*a[yy,xx]
    else:mat[i,idx(xx,yy)]=c
 a[1:-1,1:-1]=spsolve(mat.tocsr(),rhs).reshape(ny-2,nx-2)
 return a

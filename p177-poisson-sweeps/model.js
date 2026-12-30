(function(g){
function run(N,method,initial,tol,cap=50000){
if(!Number.isInteger(N)||N<4||N>40||!['jacobi','gs'].includes(method)||!['zero','checker','warm'].includes(initial)||!Number.isFinite(tol)||tol<1e-10||tol>.1||!Number.isInteger(cap)||cap<1||cap>50000)throw Error('参数超出实验边界');
let L=N+1,h=1/N,u=new Float64Array(L*L),next=new Float64Array(L*L),f=new Float64Array(L*L),exact=new Float64Array(L*L);
for(let j=1;j<N;j++)for(let i=1;i<N;i++){let k=j*L+i;exact[k]=Math.sin(Math.PI*i*h)*Math.sin(Math.PI*j*h);f[k]=2*Math.PI**2*exact[k];u[k]=initial==='checker'?((i+j)%2?-.5:.5):initial==='warm'?.7*exact[k]:0}
function metrics(){let residual=0,error=0;for(let j=1;j<N;j++)for(let i=1;i<N;i++){let k=j*L+i;residual=Math.max(residual,Math.abs((4*u[k]-u[k-1]-u[k+1]-u[k-L]-u[k+L])/(h*h)-f[k]));error=Math.max(error,Math.abs(u[k]-exact[k]))}return {residual,error}}
let sweeps=0,m=metrics(),trace=[{sweeps,...m}];
while(m.residual>tol&&sweeps<cap){for(let j=1;j<N;j++)for(let i=1;i<N;i++){let k=j*L+i,v=(u[k-1]+u[k+1]+u[k-L]+u[k+L]+h*h*f[k])/4;if(method==='gs')u[k]=v;else next[k]=v}if(method==='jacobi')[u,next]=[next,u];sweeps++;m=metrics();if(sweeps<=10||sweeps%50===0||m.residual<=tol||sweeps===cap)trace.push({sweeps,...m})}
return {N,method,initial,tol,sweeps,updates:sweeps*(N-1)**2,...m,converged:m.residual<=tol,grid:Array.from(u),trace}
}
let api={run};if(typeof module!=='undefined')module.exports=api;else g.Model=api;
})(globalThis)

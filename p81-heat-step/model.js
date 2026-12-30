(function(g){const n=(x,l,h)=>typeof x==='number'&&Number.isFinite(x)&&x>=l&&x<=h;
function run(p){const {N,r,T,eps}=p;if(!n(N,8,64)||!Number.isInteger(N)||!n(r,.1,.8)||!n(T,.00001,.1)||!n(eps,0,.01))throw Error('参数无效或超出范围');const dx=1/N,dt=r*dx*dx,x=Array.from({length:N+1},(_,j)=>j/N),mode=x.map(v=>Math.sin(Math.PI*v)),high=x.map(v=>Math.sin((N-1)*Math.PI*v)),exact=t=>x.map((_,j)=>j===0||j===N?0:mode[j]*Math.exp(-(Math.PI**2)*t)+eps*high[j]*Math.exp(-(((N-1)*Math.PI)**2)*t));
let u=exact(0),t=0,frames=[];const save=(dd)=>{const e=exact(t),rmse=Math.hypot(...u.map((y,j)=>y-e[j]))/Math.sqrt(N-1);frames.push({t,dt:dd,u:u.slice(),e,rmse,max:Math.max(...u.map(Math.abs))})};save(0);
while(t<T){const dd=Math.min(dt,T-t),rr=dd/(dx*dx),v=u.map((y,j)=>j===0||j===N?0:y+rr*(u[j-1]-2*y+u[j+1]));u=v;t=dd===T-t?T:t+dd;save(dd)}
const factors=Array.from({length:N-1},(_,j)=>1-4*r*Math.sin((j+1)*Math.PI/(2*N))**2);return {p,x,dt,frames,limit:1/(2*Math.cos(Math.PI/(2*N))**2),gmax:Math.max(...factors.map(Math.abs)),factors}}
const api={run};if(typeof module!=='undefined')module.exports=api;else g.M=api})(globalThis)

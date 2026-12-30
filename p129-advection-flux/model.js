(function(g){const n=(x,l,h)=>typeof x==='number'&&Number.isFinite(x)&&x>=l&&x<=h;
const nodes=[.9602898564975363,.7966664774136267,.525532409916329,.1834346424956498],weights=[.1012285362903763,.2223810344533745,.3137066458778873,.362683783378362];
function ref(N,t,shape){let c=((.3+t)%1+1)%1,dx=1/N;return Array.from({length:N},(_,i)=>{let l=i/N,r=(i+1)/N;if(shape==='square'){let sum=0;for(let k=-1;k<=1;k++)sum+=Math.max(0,Math.min(r,c+.15+k)-Math.max(l,c-.15+k));return sum/dx}
let mid=(l+r)/2,s=0;const val=x=>{let y=0;for(let k=-2;k<=2;k++)y+=Math.exp(-.5*((x-c-k)/.06)**2);return y};for(let j=0;j<4;j++)s+=weights[j]*(val(mid+nodes[j]*dx/2)+val(mid-nodes[j]*dx/2))/2;return s})}
function run(p){const {N,C:requested,T,shape}=p;if(!n(N,16,128)||!Number.isInteger(N)||!n(requested,.2,1.1)||!n(T,.02,2)||!['gauss','square'].includes(shape))throw Error('参数无效或超范围');let steps=Math.ceil(T*N/requested-1e-12),dt=T/steps,C=dt*N,up=ref(N,0,shape),lw=up.slice(),mass0=up.reduce((s,x)=>s+x,0)/N,frames=[];
function step(a,method){const flux=a.map((x,j)=>method==='up'?x:(x+a[(j+1)%N])/2-C*(a[(j+1)%N]-x)/2);return a.map((x,j)=>x-C*(flux[j]-flux[(j+N-1)%N]))}
function metrics(a,e){let mass=a.reduce((s,x)=>s+x,0)/N,L1=a.reduce((s,x,j)=>s+Math.abs(x-e[j]),0)/N,over=Math.max(0,Math.max(...a)-1),under=Math.max(0,-Math.min(...a));if(![mass,L1,over,under].every(Number.isFinite))throw Error('失稳超过有限数值；请缩短T');return {a:a.slice(),mass,drift:mass-mass0,L1,over,under}}
for(let i=0;i<=steps;i++){let t=i===steps?T:i*dt,e=ref(N,t,shape);frames.push({t,exact:e,up:metrics(up,e),lw:metrics(lw,e)});if(i<steps){up=step(up,'up');lw=step(lw,'lw')}}
return {p,dt,C,steps,initialMass:mass0,frames,x:Array.from({length:N},(_,i)=>(i+.5)/N)}}
const api={run,ref};if(typeof module!=='undefined')module.exports=api;else g.M=api})(globalThis)

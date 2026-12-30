const N=5,modes=['linear','cubic','quintic'];
function lattice(seed){let s=seed>>>0;return Array.from({length:N},()=>Array.from({length:N},()=>((s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296)))}
function w(t,m){return m==='linear'?t:m==='cubic'?t*t*(3-2*t):t*t*t*(10+t*(-15+6*t))}
function d(t,m){return m==='linear'?1:m==='cubic'?6*t*(1-t):30*t*t*(1-t)*(1-t)}
function dd(t,m){return m==='linear'?0:m==='cubic'?6-12*t:(60*t*(1-t)*(1-2*t)||0)}
function mix(a,b,t){return a+(b-a)*t}
function value(g,x,y,m){let i=Math.min(N-2,Math.floor(x)),j=Math.min(N-2,Math.floor(y)),u=w(x-i,m),v=w(y-j,m);return mix(mix(g[j][i],g[j][i+1],u),mix(g[j+1][i],g[j+1][i+1],u),v)}
function seam(g,axis,k,j,t,m,h=.001){let v=w(t,m),a,b,c;let f=z=>axis==='x'?value(g,z,j+t,m):value(g,j+t,z,m);if(axis==='x'){[a,b,c]=[k-1,k,k+1].map(i=>mix(g[j][i],g[j+1][i],v))}else{[a,b,c]=[k-1,k,k+1].map(i=>mix(g[i][j],g[i][j+1],v))}
let l1=(b-a)*d(1,m),r1=(c-b)*d(0,m),l2=(b-a)*dd(1,m),r2=(c-b)*dd(0,m);
let o=f(k),lm=[f(k-h),f(k-2*h),f(k-3*h)],rp=[f(k+h),f(k+2*h),f(k+3*h)];
let fdL1=(3*o-4*lm[0]+lm[1])/(2*h),fdR1=(-3*o+4*rp[0]-rp[1])/(2*h),
fdL2=(2*o-5*lm[0]+4*lm[1]-lm[2])/(h*h),fdR2=(2*o-5*rp[0]+4*rp[1]-rp[2])/(h*h);
return {l1,r1,l2,r2,fdL1,fdR1,fdL2,fdR2,jump1:Math.abs(r1-l1),jump2:Math.abs(r2-l2),fdJump1:Math.abs(fdR1-fdL1),fdJump2:Math.abs(fdR2-fdL2)}}
function experiment(){let rows=[];for(let seed=31;seed<=42;seed++){let g=lattice(seed);for(let m of modes)for(let axis of ['x','y'])for(let k=1;k<N-1;k++)for(let j=0;j<N-1;j++)for(let t of [.25,.5,.75])rows.push({seed,mode:m,axis,k,j,t,h:.001,...seam(g,axis,k,j,t,m)})}return rows}
function summarize(rows){return modes.map(mode=>{let a=rows.filter(r=>r.mode===mode),max=k=>Math.max(...a.map(x=>x[k])),rms=k=>Math.sqrt(a.reduce((s,v)=>s+v[k]**2,0)/a.length);return {mode,n:a.length,max1:max('jump1'),max2:max('jump2'),rms1:rms('jump1'),rms2:rms('jump2'),fdMax1:max('fdJump1'),fdMax2:max('fdJump2'),fdError1:Math.max(...a.map(x=>Math.max(Math.abs(x.fdL1-x.l1),Math.abs(x.fdR1-x.r1)))),fdError2:Math.max(...a.map(x=>Math.max(Math.abs(x.fdL2-x.l2),Math.abs(x.fdR2-x.r2))))}})}
if(typeof module!=='undefined')module.exports={N,modes,lattice,w,d,dd,value,seam,experiment,summarize}

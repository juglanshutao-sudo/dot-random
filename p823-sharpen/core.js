const kernel=[1,4,6,4,1];
function sample(a,n,x,y){return a[Math.max(0,Math.min(n-1,y))*n+Math.max(0,Math.min(n-1,x))]}
function blur(a,n){return a.map((_,i)=>{let x=i%n,y=i/n|0,s=0;for(let dy=-2;dy<=2;dy++)for(let dx=-2;dx<=2;dx++)s+=sample(a,n,x+dx,y+dy)*kernel[dx+2]*kernel[dy+2];return s/256})}
function sharp(a,n,method,gain){let b=method==='unsharp'?blur(a,n):a.map((v,i)=>{let x=i%n,y=i/n|0;return (sample(a,n,x-1,y)+sample(a,n,x+1,y)+sample(a,n,x,y-1)+sample(a,n,x,y+1))/4});return a.map((v,i)=>v+gain*(v-b[i]))}
function dataset(type,noise,seed,n=40){let ideal=Array.from({length:n*n},(_,i)=>{let x=i%n,y=i/n|0;return type===0?(x<n/2?65:190):type===1?(Math.abs(x-y)<2?190:65):128});let clean=blur(ideal,n);let input=clean.map(v=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return v+noise*(seed/4294967296*2-1)});return {n,type,noise,ideal,clean,input}}
function measure(d,out){let {n,ideal,clean}=d;let mse=out.reduce((s,v,i)=>s+(v-ideal[i])**2,0)/out.length,flat=out.map((v,i)=>({v,i})).filter(({i})=>Math.abs(ideal[i]-clean[i])<1e-9).map(({v,i})=>v-ideal[i]);let rms=Math.sqrt(flat.reduce((s,v)=>s+v*v,0)/flat.length),clip=out.filter(v=>v<0||v>255).length;return {mse,rms,clip}}
if(typeof module!=='undefined')module.exports={blur,sharp,dataset,measure};

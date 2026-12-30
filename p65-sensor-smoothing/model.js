(function(g){'use strict';
const num=(n,min,max,int=false)=>{if(typeof n!=='number'||!Number.isFinite(n)||n<min||n>max||(int&&!Number.isInteger(n)))throw Error('输入超出范围或不是有效数字');return n};
function filter(x,N){num(N,1,101,true);const sma=[],ema=[],a=2/(N+1);let sum=0;for(let i=0;i<x.length;i++){sum+=x[i];if(i>=N)sum-=x[i-N];sma.push(sum/Math.min(i+1,N));ema.push(i===0?x[i]:a*x[i]+(1-a)*ema[i-1])}return {sma,ema}}
function normal(seed){let s=seed>>>0;const u=()=>{s=(Math.imul(1664525,s)+1013904223)>>>0;return (s+.5)/4294967296};return ()=>Math.sqrt(-2*Math.log(u()))*Math.cos(2*Math.PI*u())}
function rmse(a,b,start=0){return Math.sqrt(a.slice(start).reduce((s,y,i)=>s+(y-b[start+i])**2,0)/(a.length-start))}
function fit(a,f){let ss=0,cc=0,sc=0,ys=0,yc=0;for(let i=500;i<a.length;i++){const s=Math.sin(2*Math.PI*f*i/100),c=Math.cos(2*Math.PI*f*i/100);ss+=s*s;cc+=c*c;sc+=s*c;ys+=a[i]*s;yc+=a[i]*c}const det=ss*cc-sc*sc,u=(cc*ys-sc*yc)/det,v=(ss*yc-sc*ys)/det;const gain=Math.hypot(u,v);return {gain,phase:gain<1e-8?null:Math.atan2(v,u)*180/Math.PI}}
function run(p){const N=num(p.N,1,101,true),seed=num(p.seed,0,4294967295,true),sigma=num(p.sigma,0,3),f=num(p.freq,.2,20),rand=normal(seed);
const stepAt=200,len=1200,truth=Array.from({length:len},(_,i)=>i>=stepAt?1:0),constant=truth.map(()=>0),sine=truth.map((_,i)=>Math.sin(2*Math.PI*f*i/100)),noise=truth.map(()=>sigma*rand()),measurement=truth.map((v,i)=>v+noise[i]);
const noisy=filter(measurement,N),flat=filter(noise,N),clean=filter(truth,N),wave=filter(sine,N),sinNoisy=filter(sine.map((v,i)=>v+noise[i]),N);
const idx=(a,t)=>a.findIndex((x,i)=>i>=stepAt&&x>=t-1e-12)-stepAt;
return {p,truth,measurement,noisy,noiseSample:noise,flat,wave,step:{sma:{t50:idx(clean.sma,.5),t90:idx(clean.sma,.9)},ema:{t50:idx(clean.ema,.5),t90:idx(clean.ema,.9)}},noise:{sma:rmse(flat.sma,constant,500),ema:rmse(flat.ema,constant,500),raw:rmse(noise,constant,500)},stepRMSE:{sma:rmse(noisy.sma,truth,100),ema:rmse(noisy.ema,truth,100)},sine:{sma:fit(wave.sma,f),ema:fit(wave.ema,f),noisySMA:rmse(sinNoisy.sma,sine,500),noisyEMA:rmse(sinNoisy.ema,sine,500)},sineTruth:sine,sinNoisy};}
const api={filter,run};if(typeof module!=='undefined')module.exports=api;else g.M=api})(globalThis);

(function(root,f){if(typeof module==='object')module.exports=f();else root.M=f()})(globalThis,()=>{
const burn=256,measured=512,N=burn+measured,rs=[2.8,3.2,3.5,3.55,3.56995,3.6,3.83,3.9,4],seeds=[.123,.271,.42,.5],delta=1e-7;
function run(r,x0,d){if(![r,x0,d].every(Number.isFinite)||r<2.5||r>4||x0<=0||x0>=1||d<1e-12||d>1e-3||x0+d>=1||x0+d===x0)throw Error('r 2.5–4，x₀∈(0,1)，扰动10⁻¹²–10⁻³且 x₀+δ<1。');let x=[x0],y=[x0+d];for(let i=0;i<N;i++){x.push(r*x[i]*(1-x[i]));y.push(r*y[i]*(1-y[i]))}
 let sum=0,zeros=0;for(let i=burn;i<N;i++){let v=Math.abs(r*(1-2*x[i]));if(v===0)zeros++;else sum+=Math.log(v)}
 let diff=x.map((v,i)=>Math.abs(v-y[i])),first=diff.findIndex(v=>v>=.01),period=null;
 for(let p=1;p<=32;p++){let ok=true;for(let i=N-127;i<=N;i++)if(Math.abs(x[i]-x[i-p])>1e-8){ok=false;break}if(ok){period=p;break}}
 return {r,x0,d,x,y,lyap:zeros?null:sum/measured,zeros,first:first<0?null:first,period,tailDiff:diff.slice(-128).reduce((a,b)=>a+b,0)/128}
}return {run,burn,measured,N,rs,seeds,delta}
})

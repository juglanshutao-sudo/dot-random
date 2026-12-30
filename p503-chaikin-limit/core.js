(function(root,f){if(typeof module==='object')module.exports=f();else root.M=f()})(globalThis,()=>{
const lerp=(a,b,t)=>a.map((x,i)=>x+(b[i]-x)*t),cross=(a,b)=>a[0]*b[1]-a[1]*b[0],area=p=>Math.abs(p.reduce((s,a,i)=>s+cross(a,p[(i+1)%p.length]),0))/2;
function cut(p){return p.flatMap((a,i)=>[lerp(a,p[(i+1)%p.length],.25),lerp(a,p[(i+1)%p.length],.75)])}
function span(p,i,t){let a=p[(i+p.length-1)%p.length],b=p[i],c=p[(i+1)%p.length];return [0,1].map(k=>.5*(1-t)**2*a[k]+(.5+t-t*t)*b[k]+.5*t*t*c[k])}
function refArea(p){let s=0;for(let i=0;i<p.length;i++){let a=p[(i+p.length-1)%p.length],b=p[i],c=p[(i+1)%p.length];let d=t=>[0,1].map(k=>(t-1)*a[k]+(1-2*t)*b[k]+t*c[k]),f=t=>cross(span(p,i,t),d(t));s+=(f(0)+4*f(.5)+f(1))/6}return Math.abs(s)/2}
function reference(p){return p.flatMap((_,i)=>Array.from({length:32},(_,j)=>span(p,i,j/32)))}
function d2seg(p,a,b){let dx=b[0]-a[0],dy=b[1]-a[1],len=dx*dx+dy*dy,t=len?Math.max(0,Math.min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/len)):0;return (p[0]-a[0]-t*dx)**2+(p[1]-a[1]-t*dy)**2}
function directed(a,b){let max=0;for(let p of a){let best=Infinity;for(let i=0;i<b.length;i++)best=Math.min(best,d2seg(p,b[i],b[(i+1)%b.length]));max=Math.max(max,best)}return Math.sqrt(max)}
function measure(p,n){if(!Number.isInteger(n)||n<0||n>6)throw Error('iteration 0–6');let poly=p;for(let i=0;i<n;i++)poly=cut(poly);let ref=reference(p),A=refArea(p),a=area(poly),gap1=directed(ref,poly),gap2=directed(poly,ref);
 return {poly,ref,area:a,target:A,err:Math.abs(a-A),gap1,gap2,gap:Math.max(gap1,gap2)}}
const radial=(n,f,phase=0)=>Array.from({length:n},(_,i)=>{let t=phase+i*2*Math.PI/n,r=f(i);return [.5+r*Math.cos(t),.5+r*Math.sin(t)]});
const cases=[{name:'正方形',p:[[.15,.15],[.85,.15],[.85,.85],[.15,.85]]},{name:'不等三角',p:[[.12,.18],[.86,.27],[.51,.91]]},{name:'正六边形',p:radial(6,()=>.4,.05)},{name:'内凹箭头',p:[[.1,.15],[.86,.5],[.1,.85],[.32,.5]]},{name:'四尖星',p:radial(8,i=>i%2?.2:.43,-Math.PI/2)}];
let state=503,r=()=>((state=(Math.imul(state,1664525)+1013904223)>>>0)/4294967296);
for(let i=0;i<3;i++)cases.push({name:'随机径向 '+(i+1),p:radial(5+i,()=>.18+.26*r(),r()*2*Math.PI)});
return {cut,span,reference,refArea,measure,area,cases}
})

const M=(()=>{const mid=(a,b)=>[(a[0]+b[0])/2,(a[1]+b[1])/2],dist=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);
function evalp(p,t){let u=1-t;return [0,1].map(j=>u*u*u*p[0][j]+3*u*u*t*p[1][j]+3*u*t*t*p[2][j]+t*t*t*p[3][j])}
function split(p){let a=mid(p[0],p[1]),b=mid(p[1],p[2]),c=mid(p[2],p[3]),d=mid(a,b),e=mid(b,c),f=mid(d,e);return [[p[0],a,d,f],[f,e,c,p[3]]]}
function lower(p,q){let xs=p.map(x=>x[0]),ys=p.map(x=>x[1]),dx=Math.max(0,Math.min(...xs)-q[0],q[0]-Math.max(...xs)),dy=Math.max(0,Math.min(...ys)-q[1],q[1]-Math.max(...ys));return Math.max(0,Math.hypot(dx,dy)-1e-12)}
function uniform(p,q){let d=Infinity,t=0;for(let i=0;i<=64;i++){let v=dist(evalp(p,i/64),q);if(v<d){d=v;t=i/64}}return {d,t,evals:65}}
function bounded(p,q,tol=1e-4){let da=dist(p[0],q),db=dist(p[3],q),d=Math.min(da,db),t=da<=db?0:1,evals=2,bounds=1,splits=0,heap=[{p,a:0,b:1,lb:lower(p,q)}],gap=Infinity;
while(heap.length){heap.sort((a,b)=>b.lb-a.lb||b.a-a.a);let v=heap.at(-1);gap=Math.max(0,d-v.lb);if(gap<=tol||splits>=100000)break;heap.pop();let [l,r]=split(v.p),m=(v.a+v.b)/2,z=dist(l[3],q);evals++;splits++;if(z<d){d=z;t=m}for(let [P,A,B] of [[l,v.a,m],[r,m,v.b]]){let lb=lower(P,q);bounds++;if(lb<=d)heap.push({p:P,a:A,b:B,lb})}}
if(!heap.length)gap=0;return {d,t,evals,bounds,splits,gap,converged:gap<=tol}}
function data(){let curves=[['straight',[[0,0],[2,0],[4,0],[6,0]]],['cusp',[[0,0],[6,0],[-6,0],[0,0]]],['loop',[[0,0],[8,8],[-8,8],[0,0]]],['arc',[[0,0],[0,7],[7,7],[7,0]]],['constant',[[1,2],[1,2],[1,2],[1,2]]],['inflect',[[-5,0],[-3,7],[3,-7],[5,0]]]],rows=[];for(let seed of [17,31,71,83,109,131]){let s=seed;function rand(){s=(Math.imul(s,1664525)+1013904223)>>>0;return (s>>>16)%17-8}curves.push(['seed '+seed,Array.from({length:4},()=>[rand(),rand()])])}for(let [shape,p]of curves)for(let q of [[1.5,2.5],[0,0],[-4,5]])rows.push({shape,p,q,uniform:uniform(p,q),bounded:bounded(p,q)});return rows}
return {evalp,uniform,bounded,data};})();if(typeof module!=='undefined')module.exports=M;

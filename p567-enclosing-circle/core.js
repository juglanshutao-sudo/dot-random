(function(g){function rng(seed){let s=seed>>>0;return ()=>((s=(Math.imul(s,1664525)+1013904223)>>>0)/4294967296)}
function d2(p,q){return (p[0]-q[0])**2+(p[1]-q[1])**2}
function one(p){return {x:p[0],y:p[1],r:0}}
function two(p,q){return {x:(p[0]+q[0])/2,y:(p[1]+q[1])/2,r:Math.sqrt(d2(p,q))/2}}
function three(p,q,r){let a=q[0]-p[0],b=q[1]-p[1],c=r[0]-p[0],d=r[1]-p[1],D=2*(a*d-b*c);if(D===0)return null;let x=((a*a+b*b)*d-b*(c*c+d*d))/D,y=(a*(c*c+d*d)-(a*a+b*b)*c)/D;return {x:p[0]+x,y:p[1]+y,r:Math.hypot(x,y)}}
function run(P,seed,exact){let checks=0,candidates=0,calls=0;function inside(c,p){checks++;return !!c&&d2([c.x,c.y],p)<=c.r*c.r+1e-9}function exhaustive(A){if(!A.length)return null;let best=null;function assess(c){if(!c)return;candidates++;if((!best||c.r<best.r)&&A.every(p=>inside(c,p)))best=c}
for(let i=0;i<A.length;i++){assess(one(A[i]));for(let j=0;j<i;j++){assess(two(A[i],A[j]));for(let k=0;k<j;k++)assess(three(A[i],A[j],A[k]))}}return best}
let c;if(exact)c=exhaustive(P);else{let a=P.slice(),random=rng(seed);for(let i=a.length-1;i>0;i--){let j=Math.floor(random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}
function welzl(n,b){calls++;if(!n||b.length===3)return exhaustive(b);let q=a[n-1],c=welzl(n-1,b);return inside(c,q)?c:welzl(n-1,[...b,q])}c=welzl(a.length,[])}
return {c,checks,candidates,calls}}
function compare(p,seed){if(!p.length||p.length>30||p.some(v=>v.length!==2||v.some(q=>!Number.isInteger(q)||Math.abs(q)>50)))throw Error('invalid points');return {inc:run(p,seed,false),ex:run(p,seed,true)}}
function points(n,seed,type){let random=rng(seed);return Array.from({length:n},(_,i)=>type==='duplicate'?[3,-2]:type==='line'?[i-((n-1)/2|0),2*(i-((n-1)/2|0))]:type==='cluster'?[Math.floor(random()*7)-3+(i===0?15:0),Math.floor(random()*7)-3]:[Math.floor(random()*41)-20,Math.floor(random()*41)-20])}
g.C={compare,points};if(typeof module!=='undefined')module.exports=g.C})(globalThis)

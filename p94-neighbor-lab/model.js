(function(g){
function generate(n,s,type){if(!Number.isInteger(n)||n<1||n>1000||!Number.isInteger(s)||s<0||s>4294967295||!['uniform','cluster','line'].includes(type))throw Error('非法参数');let a=s>>>0,r=()=>{a=(Math.imul(a,1664525)+1013904223)>>>0;return a/4294967296};return Array.from({length:n},(_,id)=>{let x=Math.floor(r()*101),y=Math.floor(r()*101);if(type==='cluster'){let c=id%2?20:80;x=c+Math.floor(r()*25)-12;y=c+Math.floor(r()*25)-12}else if(type==='line')y=x;return{id,x,y}})}
const coord=x=>Number.isInteger(x)&&x>=-1000&&x<=1000;
function valid(p,q){if(!Array.isArray(p)||p.length<1||p.length>1000||!q||!coord(q.x)||!coord(q.y))throw Error('非法数据');let seen=new Set;for(let x of p){if(!x||!coord(x.x)||!coord(x.y)||!Number.isSafeInteger(x.id)||seen.has(x.id))throw Error('非法点/重复ID');seen.add(x.id)}}
const dist=(p,q)=>(p.x-q.x)**2+(p.y-q.y)**2;
function tree(p,depth=0){if(!p.length)return null;let axis=depth%2?'y':'x',s=p.slice().sort((a,b)=>a[axis]-b[axis]||a.id-b.id),m=s.length>>1;return {point:s[m],axis,left:tree(s.slice(0,m),depth+1),right:tree(s.slice(m+1),depth+1)}}
function nearest(p,q){valid(p,q);let root=tree(p),best=null,d=Infinity,visited=[];function search(t){if(!t)return;let x=t.point,z=dist(x,q);visited.push(x.id);if(z<d||z===d&&x.id<best.id){best=x;d=z}let dx=q[t.axis]-x[t.axis],a=dx<0?t.left:t.right,b=dx<0?t.right:t.left;search(a);if(dx*dx<=d)search(b)}search(root);return{point:best,distance2:d,visits:visited.length,visited}}
function linear(p,q){valid(p,q);let best=null,d=Infinity;for(let x of p){let z=dist(x,q);if(z<d||z===d&&x.id<best.id){best=x;d=z}}return{point:best,distance2:d,visits:p.length}}
const api={generate,nearest,linear};if(typeof module!=='undefined')module.exports=api;else g.Model=api})(globalThis)

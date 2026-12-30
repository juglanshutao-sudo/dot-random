(function(root,f){if(typeof module==='object')module.exports=f();else root.M=f()})(globalThis,()=>{
const key=p=>p.join(','),edge=(a,b)=>[key(a),key(b)].sort().join('|'),neighbors=(i,w,h)=>[i%w?i-1:-1,i%w<w-1?i+1:-1,i>=w?i-w:-1,i<w*(h-1)?i+w:-1].filter(x=>x>=0);
function triangles(p,b){let t=[];for(let i=0;i<b.length;i++){let s=b[i];if(s<0)continue;let x=2*(i%p.w),y=2*(i/p.w|0),a=[[x,y],[x+2,y],[x+2,y+2],[x,y+2]],c=[x+1,y+1];for(let k=0;k<4;k++)if(s===0||k===(s+1)%4||k===(s+2)%4)t.push([a[k],a[(k+1)%4],c])}return t}
function rectangles(p,b){let t=triangles(p,b),parent=t.map((_,i)=>i),find=i=>{while(parent[i]!==i)i=parent[i];return i},shared=new Map();
 for(let [i,tri]of t.entries())for(let k=0;k<3;k++){let e=edge(tri[k],tri[(k+1)%3]);if(shared.has(e))parent[find(i)]=find(shared.get(e));else shared.set(e,i)}
 let groups=new Map();for(let[i,tri]of t.entries()){let r=find(i);if(!groups.has(r))groups.set(r,new Set());let E=groups.get(r);for(let k=0;k<3;k++){let e=edge(tri[k],tri[(k+1)%3]);if(E.has(e))E.delete(e);else E.add(e)}}
 for(let E of groups.values()){let adj={};for(let e of E){let[a,b]=e.split('|');(adj[a]??=[]).push(b);(adj[b]??=[]).push(a)}let keys=Object.keys(adj);if(!keys.length||keys.some(k=>adj[k].length!==2))return false;
 let first=keys[0],pts=[first],prev=first,cur=adj[first][0];while(cur!==first&&pts.length<=keys.length){pts.push(cur);let n=adj[cur].find(x=>x!==prev);prev=cur;cur=n}if(cur!==first||pts.length!==keys.length)return false;
 pts=pts.map(k=>k.split(',').map(Number));let corner=pts.filter((p,i)=>{let a=pts[(i+pts.length-1)%pts.length],b=pts[(i+1)%pts.length];return (p[0]-a[0])*(b[1]-p[1])-(p[1]-a[1])*(b[0]-p[0])!==0});
 if(corner.length!==4)return false;for(let i=0;i<4;i++){let a=corner[(i+3)%4],p=corner[i],b=corner[(i+1)%4];if((p[0]-a[0])*(b[0]-p[0])+(p[1]-a[1])*(b[1]-p[1])!==0)return false}
 }return true
}
function valid(p,b){if(b.length!==p.w*p.h||!b.every((v,i)=>i in p.clues?v===-1:Number.isInteger(v)&&v>=0&&v<=4))return false;return Object.entries(p.clues).every(([i,v])=>neighbors(+i,p.w,p.h).filter(j=>b[j]>0).length===v)&&rectangles(p,b)}
function solve(p){let b=Array.from({length:p.w*p.h},(_,i)=>i in p.clues?-1:0),free=b.flatMap((v,i)=>v===0?[i]:[]),r=[];function rec(k){if(k===free.length){if(valid(p,b))r.push(b.slice());return}for(let i=0;i<5;i++){b[free[k]]=i;rec(k+1)}}rec(0);return r}
return {triangles,rectangles,valid,solve,neighbors}
})

(function(root){'use strict';
const key=(a,b)=>a<b?a+':'+b:b+':'+a;
function nbr(n,i){return [i-n,i+n,i%n?i-1:-1,i%n<n-1?i+1:-1].filter(j=>j>=0&&j<n*n)}
function validate(l,black,edges){
 const n=l.n,cl=l.clues,N=n*n,B=new Set(black),E=new Set(edges),issues=[],C=new Set(Object.keys(cl).map(Number));if(B.size!==black.length||[...B].some(i=>!Number.isInteger(i)||i<0||i>=N||C.has(i)))issues.push('黑格非法');if(E.size!==edges.length)issues.push('重复线段');
 if([...B].some(i=>nbr(n,i).some(j=>B.has(j))))issues.push('相邻黑格');
 for(const [c,v] of Object.entries(cl))if(nbr(n,+c).filter(j=>B.has(j)).length!==v)issues.push('提示 '+(+c+1)+' 不符');
 const whites=Array.from({length:N},(_,i)=>i).filter(i=>!B.has(i)&&!C.has(i)),W=new Set(whites),adj=new Map(whites.map(i=>[i,[]]));
 for(const e of E){if(typeof e!=='string'||!/^\d+:\d+$/.test(e)){issues.push('非法线段');continue}const [a,b]=e.split(':').map(Number);if(key(a,b)!==e||!W.has(a)||!W.has(b)||!nbr(n,a).includes(b)){issues.push('非法线段');continue}adj.get(a).push(b);adj.get(b).push(a)}
 if(whites.length<4||whites.some(i=>adj.get(i).length!==2))issues.push('每个白格应有两条线');
 if(whites.length){let seen=new Set([whites[0]]),q=[whites[0]];for(let k=0;k<q.length;k++)for(const v of adj.get(q[k]))if(!seen.has(v)){seen.add(v);q.push(v)}if(seen.size!==whites.length)issues.push('单环未连通')}
 return {ok:issues.length===0,issues};
}
function solve(l,limit=2){
 const n=l.n,N=n*n,C=new Set(Object.keys(l.clues).map(Number)),stat=Array(N).fill(-1),out=[];for(const c of C)stat[c]=2;
 const unknown=stat.map((v,i)=>v===-1?i:-1).filter(i=>i>=0).sort((a,b)=>nbr(n,b).filter(i=>C.has(i)).length-nbr(n,a).filter(i=>C.has(i)).length);
 function viable(){
  for(const [c,num] of Object.entries(l.clues)){let cnt=0,u=0;for(const j of nbr(n,+c)){if(stat[j]===1)cnt++;if(stat[j]===-1)u++}if(cnt>num||cnt+u<num)return false}
  for(let i=0;i<N;i++)if(stat[i]===0&&nbr(n,i).filter(j=>stat[j]===0||stat[j]===-1).length<2)return false;
  return true;
 }
 function loops(){
  const W=stat.map((v,i)=>v===0?i:-1).filter(i=>i>=0);if(W.length<4||W.length%2)return;
  const wset=new Set(W),adj=new Map(W.map(i=>[i,nbr(n,i).filter(j=>wset.has(j))]));
  if(W.some(i=>adj.get(i).length<2))return;
  const start=W[0],path=[start],used=new Set(path);
  function step(i){
   if(out.length>=limit)return;
   if(path.length===W.length){if(adj.get(i).includes(start)&&path[1]<i){const edges=path.map((a,k)=>key(a,path[(k+1)%path.length])).sort();out.push({black:stat.map((v,j)=>v===1?j:-1).filter(j=>j>=0),edges})}return}
   for(const j of adj.get(i)){if(used.has(j))continue;used.add(j);path.push(j);
    let dead=false;for(const k of W)if(!used.has(k)&&adj.get(k).filter(t=>!used.has(t)||t===j||t===start).length<2){dead=true;break}
    if(!dead)step(j);path.pop();used.delete(j);if(out.length>=limit)break;
   }
  }step(start);
 }
 function rec(k){if(out.length>=limit||!viable())return;if(k===unknown.length){loops();return}const i=unknown[k];stat[i]=0;rec(k+1);if(!nbr(n,i).some(j=>stat[j]===1)){stat[i]=1;rec(k+1)}stat[i]=-1}
 rec(0);return out;
}
const C={nbr,key,validate,solve};root.Koburin=C;if(typeof module!=='undefined')module.exports=C;
})(typeof globalThis!=='undefined'?globalThis:this);

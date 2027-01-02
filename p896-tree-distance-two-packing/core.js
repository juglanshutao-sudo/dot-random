(function(root){
'use strict';
function better(x,y){if(!x)return y;if(!y)return x;if(x.weight!==y.weight)return x.weight>y.weight?x:y;if(x.picks.length!==y.picks.length)return x.picks.length<y.picks.length?x:y;for(let i=0;i<x.picks.length;i++){if(x.picks[i]!==y.picks[i])return x.picks[i]<y.picks[i]?x:y;}return x;}
function solve(p,w,rootNode=0){
 const n=w.length;if(n<1||n>64||p.length!==n||p[0]!==-1||!Number.isInteger(rootNode)||rootNode<0||rootNode>=n||w.some(x=>!Number.isSafeInteger(x)||Math.abs(x)>100000))throw Error('节点1–64、权重为有限整数，根索引有效');
 const adj=Array.from({length:n},()=>[]);
 for(let i=1;i<n;i++){let q=p[i];if(!Number.isInteger(q)||q<0||q>=i)throw Error('节点i的父节点必须编号小于i');adj[q].push(i);adj[i].push(q);}
 const states=Array(n),children=Array.from({length:n},()=>[]),parent=Array(n).fill(-1),merges=[];
 function rec(u,pa){
  parent[u]=pa;let D=[{weight:w[u],picks:[u]},null,null,{weight:0,picks:[]}];
  for(let v of adj[u])if(v!==pa){children[u].push(v);let E=rec(v,u),N=[null,null,null,null];let feasible=0;
   for(let a=0;a<=3;a++)if(D[a])for(let b=0;b<=3;b++)if(E[b]){let c=Math.min(3,b+1);if(a+c<3)continue;let k=Math.min(a,c);feasible++;let z={weight:D[a].weight+E[b].weight,picks:[...D[a].picks,...E[b].picks].sort((a,b)=>a-b)};N[k]=better(N[k],z);}
   merges.push({u,v,feasible,after:N.map(x=>x?.weight??null)});D=N;
  }
  states[u]=D;return D;
 }
 const D=rec(rootNode,-1),best=D.reduce(better,null);
 return {weight:best.weight,picks:best.picks,states,children,parent,root:rootNode,merges};
}
const api={solve};if(typeof module!=='undefined')module.exports=api;root.Lab=api;
})(typeof window==='undefined'?globalThis:window);

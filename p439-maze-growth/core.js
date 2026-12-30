(function(root,f){if(typeof module==='object')module.exports=f();else root.M=f()})(globalThis,()=>{
const neighbors=(i,n)=>[i%n?i-1:-1,i%n<n-1?i+1:-1,i>=n?i-n:-1,i<n*(n-1)?i+n:-1].filter(x=>x>=0);
const rng=seed=>()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
function generate(n,seed,type){
 if(!Number.isInteger(n)||n<2||n>24||!Number.isInteger(seed)||seed<0||seed>4294967295||!['dfs','prim'].includes(type))throw Error('边长 2–24，种子 0–4294967295 的整数');
 const r=rng(seed),pick=x=>Math.floor(r()*x.length),seen=new Set([0]),edges=[];
 if(type==='dfs'){let stack=[0];while(stack.length){let u=stack.at(-1),a=neighbors(u,n).filter(x=>!seen.has(x));if(a.length){let v=a[pick(a)];seen.add(v);edges.push([u,v]);stack.push(v)}else stack.pop()}}
 else{let f=neighbors(0,n).map(v=>[0,v]);while(f.length){let k=pick(f),[u,v]=f[k];f[k]=f.at(-1);f.pop();if(seen.has(v))continue;seen.add(v);edges.push([u,v]);for(let w of neighbors(v,n))if(!seen.has(w))f.push([v,w])}}
 return edges;
}
function stats(edges,n){let adj=Array.from({length:n*n},()=>[]);for(let[u,v]of edges){adj[u].push(v);adj[v].push(u)}
 function bfs(start){let d=Array(n*n).fill(-1),parent=Array(n*n).fill(-1),q=[start];d[start]=0;for(let i=0;i<q.length;i++)for(let v of adj[q[i]])if(d[v]<0){d[v]=d[q[i]]+1;parent[v]=q[i];q.push(v)}let end=q.reduce((a,b)=>d[b]>d[a]?b:a,start);return {end,d,parent,count:q.length}}
 let a=bfs(0),b=bfs(a.end),path=[];for(let u=b.end;u>=0;u=b.parent[u])path.push(u);
 let count=k=>adj.filter(a=>a.length===k).length;
 return {connected:a.count,dead:count(1),straight:count(2),branch3:count(3),branch4:count(4),diameter:b.d[b.end],path};
}
return {neighbors,generate,stats};
});

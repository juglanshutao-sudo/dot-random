(function(root,f){if(typeof module==='object')module.exports=f();else root.M=f()})(globalThis,()=>{
const edges=[...Array.from({length:12},(_,i)=>[(i/3|0)*4+i%3,(i/3|0)*4+i%3+1]),...Array.from({length:12},(_,i)=>[i,i+4])],cells=Array.from({length:9},(_,i)=>{let y=i/3|0,x=i%3;return [i,i+3,12+y*4+x,13+y*4+x]});
const adj=Array.from({length:16},(_,u)=>edges.flatMap(([a,b],i)=>a===u?[[b,i]]:b===u?[[a,i]]:[]));
function loop(b){let d=Array(16).fill(0);for(let i=0;i<24;i++)if(b[i])for(let u of edges[i])d[u]++;if(!d.some(x=>x)||d.some(x=>x!==0&&x!==2))return false;let s=d.findIndex(x=>x),q=[s],seen=new Set(q);for(let u of q){}for(let i=0;i<q.length;i++)for(let[v,e]of adj[q[i]])if(b[e]&&!seen.has(v)){seen.add(v);q.push(v)}return seen.size===d.filter(x=>x).length}
function valid(p,b){return b.length===24&&b.every(x=>x===0||x===1)&&loop(b)&&Object.entries(p.clues).every(([i,n])=>cells[i].reduce((s,e)=>s+b[e],0)===n)}
function cycles(){let r=[];for(let s=0;s<16;s++){let seen=new Set([s]),path=[],vertices=[s];function dfs(u){for(let [v,e]of adj[u]){if(v===s){if(path.length>=3&&vertices[1]<u){let b=Array(24).fill(0);for(let i of [...path,e])b[i]=1;r.push(b)}continue}if(v<s||seen.has(v))continue;seen.add(v);path.push(e);vertices.push(v);dfs(v);vertices.pop();path.pop();seen.delete(v)}}dfs(s)}return r}
return {edges,cells,loop,valid,cycles}
})

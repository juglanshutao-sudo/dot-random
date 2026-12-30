(function(root,f){if(typeof module==='object')module.exports=f();else root.M=f()})(globalThis,()=>{
function neighbors(i,n){return [i%n?i-1:-1,i%n<n-1?i+1:-1,i>=n?i-n:-1,i<n*(n-1)?i+n:-1].filter(x=>x>=0)}
function score(p,board,i){let q=neighbors(i,p.n).filter(j=>board[j]===1),seen=new Set(q);for(let k=0;k<q.length;k++)for(let j of neighbors(q[k],p.n))if(board[j]===1&&!seen.has(j)){seen.add(j);q.push(j)}return seen.size}
function valid(p,b){return b.length===p.n*p.n&&b.every(i=>i===0||i===1)&&Object.entries(p.clues).every(([i,v])=>b[i]===0&&score(p,b,+i)===v)}
function solve(p){let f=Array.from({length:p.n*p.n},(_,i)=>i).filter(i=>!(i in p.clues)),r=[];for(let k=0;k<2**f.length;k++){let b=Array(p.n*p.n).fill(0);for(let i=0;i<f.length;i++)b[f[i]]=k>>i&1;if(valid(p,b))r.push(b)}return r}
return {neighbors,score,valid,solve};
})

const assert=require('node:assert/strict'), {solve}=require('./core.js');
let cases=0;
function oracle(p,w){let n=w.length,adj=Array.from({length:n},()=>[]);for(let i=1;i<n;i++){adj[i].push(p[i]);adj[p[i]].push(i)}let dist=adj.map((_,s)=>{let d=Array(n).fill(Infinity);d[s]=0;let q=[s];for(let x of q)for(let a of adj[x])if(d[a]===Infinity){d[a]=d[x]+1;q.push(a)}return d});let best=0;for(let m=0;m<2**n;m++){let picks=[],v=0,ok=true;for(let i=0;i<n;i++)if(m&(1<<i)){if(picks.some(j=>dist[i][j]<3)){ok=false;break}picks.push(i);v+=w[i]}if(ok)best=Math.max(best,v)}return {best,dist}}
function check(p,w){let o=oracle(p,w);for(let r of new Set([0,w.length-1])){let z=solve(p,w,r);assert.equal(z.weight,o.best);assert.equal(z.picks.reduce((a,i)=>a+w[i],0),z.weight);assert.equal(new Set(z.picks).size,z.picks.length);for(let a of z.picks)for(let b of z.picks)if(a!==b)assert.ok(o.dist[a][b]>=3);cases++}}
for(let n=1;n<=7;n++){check([-1,...Array(n-1).fill(0)],Array.from({length:n},(_,i)=>i-2));check([-1,...Array.from({length:n-1},(_,i)=>i)],Array.from({length:n},(_,i)=>i%3))}
let seed=34;function rnd(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296}
for(let t=0;t<300;t++){let n=1+Math.floor(rnd()*13),p=[-1],w=[];for(let i=1;i<n;i++)p.push(Math.floor(rnd()*i));for(let i=0;i<n;i++)w.push(Math.floor(rnd()*22)-7);check(p,w)}
assert.throws(()=>solve([-1,0,0],[1,2],0));assert.throws(()=>solve([-1,2,1],[1,2,3],0));console.log('Distance-2 tree independent subset oracle cases',cases);

const assert=require('node:assert/strict'),{solve,make,parse}=require('./model.js');
function brute(n,e){for(let k=1;k<=n;k++){for(let m=0;m<k**n;m++){let t=m,a=[];for(let j=0;j<n;j++){a.push(t%k);t=Math.floor(t/k)}if(e.every(([u,v])=>a[u-1]!==a[v-1]))return k}}}
for(const [n,e,k] of [[1,[],1],[4,[],1],[3,[[1,2],[2,3],[1,3]],3],[5,[[1,2],[2,3],[3,4],[4,5],[1,5]],3],[4,[[1,2],[2,3],[3,4],[4,1]],2]])assert.equal(solve(n,e).exact.count,k);
let cases=0;for(const n of [3,5,7])for(const density of [0,20,50,80,100])for(let seed=1;seed<=12;seed++){const e=make(n,density,seed),r=solve(n,e);assert.equal(r.exact.count,brute(n,e));for(const a of [r.greedy,r.dsatur,r.exact]){assert(e.every(([u,v])=>a.colors[u-1]!==a.colors[v-1]));assert.equal(a.count,Math.max(...a.colors));assert(a.count>=r.exact.count)}cases++}
assert.throws(()=>solve(10,[]));assert.throws(()=>solve(3,[[1,1]]));assert.throws(()=>parse('1>2',3));assert.deepEqual(parse('1-2,2-1',3),[[1,2]]);
console.log('PASS',cases,'independent full color assignment enumerations + basic graphs and malformed input');

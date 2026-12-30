const assert=require('assert/strict'),{solve,seedGraph,parseGraph}=require('./model.js');
let cases=0;for(let n=1;n<=14;n++)for(let d of [0,15,50,85,100])for(let s=1;s<=4;s++){
let A=seedGraph(n,d,s),r=solve(A);
assert.equal(r.best.length,r.exact.length);assert.equal(r.subsets,2**n);assert(r.best.every((i,k)=>r.best.slice(k+1).every(j=>A[i][j])));cases++;
}
assert.throws(()=>parseGraph('2','0 2'));assert.equal(solve(parseGraph('3','0 1\n1 2')).best.length,2);
console.log(cases+' graphs exact independent subset oracle; witness, complete/empty, invalid edges PASS');

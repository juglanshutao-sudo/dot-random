const assert=require('node:assert/strict'),{bm,parse,extend,oracle,generate}=require('./model.js');
const cases=[[[0,0,0],2,0],[[1,1,1,1,1],7,1],[[1,0,0,0],3,1],[[1,1,2,3,5,1,6,0,6,6],7,2],[[],2,0],[[0,0,1],2,3]];
for(const [s,p,L] of cases){const r=bm(s,p);assert.equal(r.L,L);assert.equal(r.L,oracle(s,p));assert.equal(extend(s,p,r,3).length,s.length+3)}
let tested=0;for(const p of [2,3])for(let n=0;n<=7;n++)for(let m=0;m<p**n;m++){let a=m,s=[];for(let i=0;i<n;i++){s.push(a%p);a=Math.floor(a/p)}const r=bm(s,p);assert.equal(r.L,oracle(s,p));for(let i=r.L;i<s.length;i++)assert.equal((s[i]+r.C.slice(1).reduce((v,c,j)=>v+c*s[i-j-1],0))%p,0);tested++}
for(const p of [5,7,11,17,101])for(let k=1;k<=6;k++){const s=generate([1,...Array(k-1).fill(0)],Array(k).fill(1),p,24);const r=bm(s,p);assert.equal(r.L,oracle(s,p));assert.deepEqual(extend(s.slice(0,20),p,bm(s.slice(0,20),p),4),s)}
assert.throws(()=>parse('1,3',3));assert.throws(()=>bm([1],4));assert.throws(()=>bm(Array(65).fill(0),2));assert.throws(()=>extend([1],2,{L:1,C:[1,1]},33));console.log('PASS',tested,'exhaustive finite prefixes, Gaussian feasibility oracle, 30 generated examples');

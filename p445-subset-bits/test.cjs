const assert=require('node:assert/strict'),{solve,brute,generate,parse}=require('./model.js');
for(const [w,t,yes] of [[[2,3,7],12,true],[[2,3,7],11,false],[[],0,true],[[2],4,false],[[0,0,3],3,true],[[1000000],5,false]]){
 const r=solve(w,t);assert.equal(r.reachable,yes);assert.equal(r.bits.toString(2),brute(w,t).toString(2));}
let n=0;for(const mode of ['uniform','multiples','nearcap'])for(const k of [0,4,8,12])for(const t of [0,19,128,257])for(let s=1;s<=8;s++){const w=generate(k,t,s,mode),r=solve(w,t);assert.equal(r.bits,brute(w,t));assert.equal(r.scalarUpdates,w.reduce((v,x)=>v+Math.max(0,t+1-x),0));n++}
assert.deepEqual(parse('0, 3  7'),[0,3,7]);assert.deepEqual(parse(''),[]);
for(const bad of ['1.2','-1','0x10','1e3','1000001','1,,2','1,']) assert.throws(()=>parse(bad));assert.throws(()=>solve([1],8193));assert.throws(()=>solve(Array(97).fill(1),1));
console.log('PASS',n,'seeded brute comparisons, domain and count boundaries');

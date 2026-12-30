const assert=require('node:assert/strict'),{run,make,naive}=require('./model.js');
for(const [s,p,idx] of [['aaaa','aa',[0,1,2]],['🎄a🎄','🎄',[0,2]],['','x',[]],['abc','abcd',[]],['abca','a',[0,3]]]){
for(const q of [3,5,17,101,1000003]){const r=run(s,p,q);assert.deepEqual(r.positions,idx);assert.deepEqual(r.kmpPositions,idx);}}
const c=run('adad','a',3);assert(c.collisions>0);assert.deepEqual(c.positions,[0,2]);
let tests=0;for(const n of [16,128,1024])for(const m of [1,4,16,128])for(const mode of ['uniform','periodic','nearhit'])for(const q of [3,5,17,101,1000003])for(let seed=1;seed<=6;seed++){const {s,p}=make(n,m,seed,mode),r=run(s,p,q);assert.deepEqual(r.positions,naive(s,p));assert.equal(r.candidates,r.collisions+r.positions.length);assert.equal(r.hashChecks,Math.max(0,n-m+1));assert(r.verifications<=r.candidates*m);tests++;}
assert.throws(()=>run('a','',3));assert.throws(()=>run('a','a',2));assert.throws(()=>run('a'.repeat(2049),'a',3));assert.throws(()=>run('a','a'.repeat(129),3));console.log('PASS',tests,'controlled full output/naive comparisons + collisions, bounds and Unicode');

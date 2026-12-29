const assert=require('node:assert/strict');const {simulate,benchmark}=require('./model.js');
let t=[{name:'A',cost:2,period:5},{name:'B',cost:4,period:7}];let abc=simulate(t,35,'EDF'),rm=simulate(t,35,'RM');
assert.equal(abc.trace.length,35);assert.equal(abc.missed.length,0);assert.ok(rm.missed.length>0);
let one=simulate([{name:"A",cost:2,period:5}],10,'RM');assert.equal(one.idle,6);assert.equal(one.done,2);assert.equal(one.evaluatedDone,2);
assert.throws(()=>simulate([{name:'A',cost:5,period:2}],10,'RM'));assert.throws(()=>simulate(t,0,'EDF'));
let b=benchmark(27,80);assert.deepEqual(b,benchmark(27,80));assert.ok(b.witness);assert.ok(b.rows.filter(r=>r.u<=1+1e-12).every(r=>r.edf===0));assert.equal(b.bins.reduce((s,x)=>s+x.n,0),80);
for(const r of b.rows){let z=simulate(r.tasks,400,'EDF');assert.equal(z.evaluatedDone+z.missed.length,z.evaluated);assert.equal(z.trace.filter(x=>x===-1).length,z.idle);}
console.log(JSON.stringify({test:'single, witness, invalid input, deterministic seed, feasible EDF sample, invariants',knownWitness:{edf:abc.missed.length,rm:rm.missed.length},benchmark:b.bins,witness:b.witness},null,2));

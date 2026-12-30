const {test}=require('node:test'),a=require('node:assert/strict'),M=require('./core.js');
test('all seeded integer cells versus independent oracle',()=>{let r=M.data();a.equal(r.length,156);for(const x of r){a.equal(x.decider,x.truth);if(x.truth==='cross')a.equal(x.fixed,'A');}});
test('opposite topologies and exact tie',()=>{a.equal(M.evaluate([5,-1,5,-1]).truth,'A');a.equal(M.evaluate([1,-5,1,-5]).truth,'B');a.equal(M.evaluate([1,-1,1,-1]).truth,'cross');a.throws(()=>M.evaluate([0,-1,2,-1]));});

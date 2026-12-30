const assert=require('node:assert/strict'),M=require('./model.js');
assert.equal(M.solve([0,0,1,1],0),0);assert.equal(M.solve([0,0,1,1],1),1);
assert.ok(Math.abs(M.solve([0,0,1,1],.37)-.37)<1e-9);
assert.ok(M.solve([.1,2,.9,2],.5)>1);
assert.throws(()=>M.solve([1.1,0,1,1],.5));assert.throws(()=>M.solve([0,0,1,1],-1));
console.log('6 tests pass')

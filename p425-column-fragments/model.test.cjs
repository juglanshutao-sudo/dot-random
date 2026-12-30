const assert=require('node:assert/strict'),M=require('./model.js');
assert.deepEqual(M.config(2,100,8,true),{columns:2,height:100,cards:8,avoid:true});
assert.throws(()=>M.config(1,100,8,true));assert.throws(()=>M.config(3,NaN,8,true));assert.throws(()=>M.config(3,100,0,true));assert.throws(()=>M.config(3,100,8,0));
console.log('5 tests passed')

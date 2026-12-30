const assert=require('node:assert/strict'),M=require('./model.js');
assert.ok(Math.abs(M.calc(60,4,20).ratio-2)<1e-12);
assert.equal(M.calc(20,4,20).effective,'bevel');
assert.equal(M.calc(90,4,20).effective,'miter');
assert.throws(()=>M.calc(0,4,20));assert.throws(()=>M.calc(90,.9,20));
console.log('5 checks passed')

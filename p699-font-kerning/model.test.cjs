const {test}=require('node:test'),a=require('node:assert/strict'),M=require('./model');test('difference',()=>{a.equal(M.delta(10,9),-1);a.equal(M.delta(10,10),0);a.throws(()=>M.delta(NaN,2))})

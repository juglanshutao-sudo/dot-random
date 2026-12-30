const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('straight path',()=>{a.deepEqual(m.straight(20,10,false),[50,70]);a.deepEqual(m.straight(20,10,true),[270,70]);a.equal(m.offset('40%',280),112)});
test('domain',()=>a.throws(()=>m.offset('bad',280)));

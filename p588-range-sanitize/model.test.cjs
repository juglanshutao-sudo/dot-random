const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('sanitize',()=>{a.equal(m.pred('3',0),4);a.equal(m.pred('',0),6);a.equal(m.pred('100',3),7);a.equal(m.pred('-100',1),-3);a.equal(m.pred('.3',2),.4)});
test('invalid preset',()=>a.throws(()=>m.pred('1',5)));

const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('span geometry',()=>{a.deepEqual(m.pred(2,7,6),{col:114,spanY:96,height:200});a.deepEqual(m.pred(3,4,3),{col:72,spanY:48,height:104})});
test('invalid',()=>a.throws(()=>m.pred(4,4,3)));

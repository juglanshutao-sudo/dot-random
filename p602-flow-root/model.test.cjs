const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('float bounds',()=>{a.deepEqual(m.pred(96,24,false),[24,72]);a.deepEqual(m.pred(96,24,true),[96,0]);a.deepEqual(m.pred(48,168,true),[168,0])});
test('domain',()=>a.throws(()=>m.pred(-1,24,false)));

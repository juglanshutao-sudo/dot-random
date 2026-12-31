const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('viewport',()=>{a.deepEqual(m.pred(60,60,'meet'),[20,30,60,30]);a.deepEqual(m.pred(100,40,'meet'),[30,15,80,40]);a.deepEqual(m.pred(60,40,'none'),[20,15,60,40])});
test('range',()=>a.throws(()=>m.pred(20,60,'meet')));

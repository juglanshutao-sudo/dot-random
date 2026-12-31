const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('normalize',()=>{a.deepEqual(m.pred(null,null),{max:1,value:0,position:-1,indeterminate:true});a.deepEqual(m.pred('10','99'),{max:10,value:10,position:1,indeterminate:false});a.deepEqual(m.pred('0','bad'),{max:1,value:0,position:0,indeterminate:false});a.deepEqual(m.pred('2.5','2.25'),{max:2.5,value:2.25,position:.9,indeterminate:false})});
test('domain',()=>a.throws(()=>m.pred('foo',null)));

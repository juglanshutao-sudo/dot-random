const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('norm',()=>{a.deepEqual(m.pred(0,0,0,0),{min:0,max:1,value:0,low:0,high:1,optimum:.5});a.deepEqual(m.pred(1,2,3,4),{min:0,max:10,value:10,low:8,high:8,optimum:10});a.deepEqual(m.pred(4,0,0,1),{min:5,max:5,value:5,low:5,high:5,optimum:5})});
test('domain',()=>a.throws(()=>m.pred(5,0,0,0)));

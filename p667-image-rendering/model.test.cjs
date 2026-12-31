const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('integer nearest',()=>{a.deepEqual(m.nearest(0,8,0,0),m.palette[0]);a.deepEqual(m.nearest(0,8,2,0),m.palette[1]);a.deepEqual(m.nearest(0,8,7,7),m.palette[0])});
test('domain',()=>a.throws(()=>m.nearest(0,10,0,0)));

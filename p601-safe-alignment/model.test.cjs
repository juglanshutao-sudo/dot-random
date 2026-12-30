const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('positions',()=>{a.equal(m.x(220,'center',true),0);a.equal(m.x(220,'center',false),-40);a.equal(m.x(220,'end',false),-80);a.equal(m.x(80,'end',true),60)});
test('domain',()=>a.throws(()=>m.x(221,'center',true)));

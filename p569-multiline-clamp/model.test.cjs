const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('domain',()=>{a.equal(m.valid('hello',120,2),true);a.equal(m.valid('',120,2),false);a.equal(m.valid('hello',121,2),false);a.equal(m.valid('hello',120,6),false);a.equal(m.valid('x'.repeat(161),120,1),false)});
test('line box',()=>{a.equal(m.expected(5,2),2);a.equal(m.expected(1,4),1)});

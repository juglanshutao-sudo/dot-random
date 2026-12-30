const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('gutter model',()=>{a.equal(m.expected('auto',false,15),0);a.equal(m.expected('auto',true,15),15);a.equal(m.expected('stable',false,15),15);a.equal(m.expected('stable both-edges',true,15),30);a.equal(m.expected('stable',true,0),0)});
test('invalid',()=>a.throws(()=>m.expected('fake',false,15)));

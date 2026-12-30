const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('min',()=>{a.deepEqual(m.expected('anywhere',180,160,10),[10,124]);a.deepEqual(m.expected('break-word',180,160,10),[160,160]);a.deepEqual(m.expected('normal',240,160,10),[160,184])});
test('domain',()=>a.throws(()=>m.expected('x',180,160,10)));

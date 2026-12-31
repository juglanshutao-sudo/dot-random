const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('baseline',()=>{a.equal(m.ref('empty',50,null),50);a.equal(m.ref('hidden',50,15),50);a.equal(m.ref('text',50,15),15);a.equal(m.shift('8px'),8);a.equal(m.shift('-8px'),-8)});
test('range',()=>a.throws(()=>m.ref('bad',50,15)));

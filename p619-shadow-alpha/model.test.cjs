const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('areas',()=>{a.equal(m.area('bars','drop'),2*16*44);a.equal(m.area('ring','drop'),64*48-32*24);a.equal(m.area('bars','box'),4800);a.equal(m.area('solid','drop'),4800)});
test('domain',()=>a.throws(()=>m.area('fake','box')));

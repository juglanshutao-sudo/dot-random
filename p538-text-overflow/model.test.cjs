const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('valid and clipping side',()=>{a.equal(m.valid('abc',120,'ltr'),true);a.equal(m.valid('abc',301,'ltr'),false);a.equal(m.valid('x'.repeat(81),120,'rtl'),false);a.equal(m.side('rtl'),'left');a.equal(m.side('ltr'),'right')});
test('overflow',()=>{a.equal(m.overflows(80,80),false);a.equal(m.overflows(120,80),true)});

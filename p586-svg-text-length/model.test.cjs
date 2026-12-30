const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('width methods',()=>{a.deepEqual(m.pred(10,20,60,6,120,2,'spacing'),[34,44]);a.deepEqual(m.pred(10,20,60,6,120,2,'spacingAndGlyphs'),[20,40])});
test('invalid',()=>a.throws(()=>m.pred(10,20,60,1,120,2,'spacing')));

const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('boxes',()=>{a.deepEqual(m.pred(20,20,30,8,'border-box'),{outer:[76,76],content:[0,0]});a.deepEqual(m.pred(140,70,12,4,'content-box'),{outer:[172,102],content:[140,70]});a.deepEqual(m.pred(140,70,12,4,'border-box'),{outer:[140,70],content:[108,38]})});
test('domain',()=>a.throws(()=>m.pred(-1,20,30,8,'border-box')));

const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('scale geometry',()=>{a.deepEqual(m.pred(1.5,'center','transform'),{rect:[-20,-12.5,120,75],siblingX:88,footprint:[128,50]});a.deepEqual(m.pred(.5,'end','zoom'),{rect:[0,0,40,25],siblingX:48,footprint:[88,30]})});
test('invalid',()=>a.throws(()=>m.pred(-1,'center','zoom')));

const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('containment',()=>{a.deepEqual(m.predict('block',120,70,0,0,true),{item:[0,0],outer:[0,0]});a.deepEqual(m.predict('grid',120,70,80,40,true),{item:[80,40],outer:[138,40]});a.deepEqual(m.predict('grid',64,24,220,100,false),{item:[64,24],outer:[122,30]})});
test('domain',()=>a.throws(()=>m.predict('invalid',120,70,0,0,true)));

const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('units',()=>{a.equal(m.t(60,20,80,'objectBoundingBox'),.5);a.equal(m.t(60,20,80,'userSpaceOnUse'),40/180);a.equal(m.t(0,20,80,'userSpaceOnUse'),0);a.deepEqual(m.mix([0,0,0],[255,255,255],.5),[128,128,128])});
test('domain',()=>a.throws(()=>m.t(50,20,0,'objectBoundingBox')));

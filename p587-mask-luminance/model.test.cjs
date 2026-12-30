const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('alpha',()=>{a.equal(m.mask([0,0,0],1,'alpha'),1);a.equal(m.mask([0,0,0],1,'luminance'),0);a.ok(Math.abs(m.mask([255,255,255],.5,'luminance')-.5)<1e-12);a.deepEqual(m.blend([0,0,0],[255,255,255],.5),[128,128,128])});
test('domain',()=>a.throws(()=>m.mask([256,0,0],1,'alpha')));

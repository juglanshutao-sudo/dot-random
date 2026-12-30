const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('known colors',()=>{a.deepEqual(m.pred([255,0,0],[0,255,0],1,'multiply'),[0,0,0]);a.deepEqual(m.pred([255,0,0],[0,255,0],1,'screen'),[255,255,0]);a.deepEqual(m.pred([255,0,0],[0,255,0],.5,'normal'),[128,128,0])});
test('range',()=>a.throws(()=>m.pred([256,1,2],[0,0,0],1,'screen')));

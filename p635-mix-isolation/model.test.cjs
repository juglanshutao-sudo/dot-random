const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('isolation',()=>{a.deepEqual(m.pred([255,0,0],[0,255,0],1,'multiply',false,false),[0,0,0]);a.deepEqual(m.pred([255,0,0],[0,255,0],1,'multiply',true,false),[255,0,0]);a.deepEqual(m.pred([255,0,0],[0,255,0],1,'multiply',true,true),[0,0,0]);a.deepEqual(m.pred([255,0,0],[0,255,0],.5,'normal',true,false),[128,128,0])});
test('domain',()=>a.throws(()=>m.pred([256,0,0],[0,255,0],1,'multiply',true,false)));

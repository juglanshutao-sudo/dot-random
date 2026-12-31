const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('overlap',()=>{a.deepEqual(m.pred([255,0,0],[0,0,255],[255,255,255],.5,'group','overlap'),[128,128,255]);a.deepEqual(m.pred([255,0,0],[0,0,255],[255,255,255],.5,'child','overlap'),[128,64,191]);a.deepEqual(m.pred([255,0,0],[0,0,255],[255,255,255],.5,'child','A'),[255,128,128])});
test('domain',()=>a.throws(()=>m.pred([255,0,0],[0,0,255],[255,255,255],-1,'group','overlap')));

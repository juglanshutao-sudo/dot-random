const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('shape bands',()=>{a.equal(m.x(96,0,'none'),96);a.equal(m.x(96,4,'circle'),0);a.equal(m.x(96,1,'circle'),96);a.ok(m.x(96,0,'circle')<96)});
test('range',()=>a.throws(()=>m.x(80,0,'circle')));

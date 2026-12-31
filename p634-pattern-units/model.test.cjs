const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('pitch',()=>{a.deepEqual(m.pred(90,80,120,60,'objectBoundingBox','userSpaceOnUse'),{origin:[90,80],pitch:[30,30],motif:[6,10]});a.deepEqual(m.pred(90,80,120,60,'userSpaceOnUse','objectBoundingBox'),{origin:[0,0],pitch:[20,20],motif:[9,15]})});
test('domain',()=>a.throws(()=>m.pred(90,80,0,60,'userSpaceOnUse','objectBoundingBox')));

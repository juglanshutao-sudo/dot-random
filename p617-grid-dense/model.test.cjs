const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('holes',()=>{a.deepEqual(m.place(3,[2,2,1],false),[[0,0],[1,0],[1,2]]);a.deepEqual(m.place(3,[2,2,1],true),[[0,0],[1,0],[0,2]])});
test('invalid',()=>a.throws(()=>m.place(3,[4],true)));

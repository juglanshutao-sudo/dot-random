const test=require('node:test'),a=require('node:assert/strict'),C=require('./model.js');
test('opaque',()=>a.deepEqual(C.over([255,0,0,1],[0,0,255,0.5]),[255,0,0,1]));
test('two alpha',()=>{let r=C.over([255,0,0,0.5],[0,0,255,0.5]);a.deepEqual(r,[170,0,85,0.75])});
test('order',()=>{let r=C.over([0,0,255,0.5],[255,0,0,0.5]);a.deepEqual(r,[85,0,170,0.75])});
test('zero',()=>a.deepEqual(C.over([255,0,0,0],[0,0,255,0]),[0,0,0,0]));
test('invalid',()=>{for(let s of ['','red','#abc','000000','#zzzzzz'])a.throws(()=>C.input(s,'0.5'));for(let n of ['','-0.1','1.01','NaN'])a.throws(()=>C.input('#123456',n))});

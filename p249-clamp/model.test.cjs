const test=require('node:test'),a=require('node:assert/strict'),C=require('./model.js');
test('ascending',()=>{let x=C.solve(320,16,1280,40);a.equal(x.vw,2.5);a.equal(x.intercept,8);a.deepEqual([x.at(240),x.at(800),x.at(1600)],[16,28,40])});
test('descending',()=>{let x=C.solve(320,40,1280,16);a.equal(x.vw,-2.5);a.deepEqual([x.at(240),x.at(800),x.at(1600)],[40,28,16])});
test('constant',()=>{let x=C.solve(320,24,1280,24);a.equal(x.at(2000),24)});
test('endpoints',()=>{let x=C.solve(375,13,1440,29);a.ok(Math.abs(x.at(375)-13)<1e-9);a.ok(Math.abs(x.at(1440)-29)<1e-9)});
test('invalid',()=>{a.throws(()=>C.solve(320,12,320,32));a.throws(()=>C.solve(320,-2,1200,32));a.throws(()=>C.solve(200,30,400,32))});

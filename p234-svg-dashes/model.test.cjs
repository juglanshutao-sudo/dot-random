const test=require('node:test'),a=require('node:assert/strict'),D=require('./model.js');
test('even',()=>a.deepEqual(D.solve(20,'5 3',0).intervals,[[0,5],[8,13],[16,20]]));
test('odd duplicates',()=>{let r=D.solve(20,'3 2 1',0);a.deepEqual(r.pattern,[3,2,1,3,2,1]);a.equal(r.period,12)});
test('offset',()=>{a.deepEqual(D.solve(20,'5 3',2).intervals,[[0,3],[6,11],[14,19]]);a.deepEqual(D.solve(20,'5 3',-2).intervals,[[2,7],[10,15],[18,20]])});
test('solid and zero',()=>{a.deepEqual(D.solve(20,'0 0',-2).intervals,[[0,20]]);a.equal(D.solve(20,'0 5',0).painted,0)});
test('invalid',()=>{for(let s of ['-1 4','1,,2','0.5',''])a.throws(()=>D.solve(20,s,0));a.throws(()=>D.solve(0,'1',0))});

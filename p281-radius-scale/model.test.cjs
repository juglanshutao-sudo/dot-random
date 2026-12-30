const test=require('node:test'),a=require('node:assert/strict'),R=require('./model.js');
test('all corners',()=>{let r=R.solve(100,50,Array(4).fill([100,100]));a.equal(r.factor,.25);a.deepEqual(r.used,Array(4).fill([25,25]))});
test('asymmetric',()=>{let r=R.solve(100,100,[[80,10],[40,30],[10,20],[10,20]]);a.ok(Math.abs(r.factor-100/120)<1e-12)});
test('no overlap',()=>a.equal(R.solve(100,100,Array(4).fill([20,30])).factor,1));
test('zero',()=>a.equal(R.solve(100,100,Array(4).fill([0,0])).factor,1));
test('invalid',()=>{a.throws(()=>R.solve(0,100,Array(4).fill([10,10])));a.throws(()=>R.solve(100,100,Array(4).fill([0,10])));a.throws(()=>R.solve(100,100,Array(4).fill([-1,-1])))});
test('diagonal overlap must satisfy all corner ellipses',()=>{let r=R.solve(100,100,[[100,100],[0,0],[100,100],[0,0]]);a.equal(r.factor,1);a.equal(R.classify(100,100,r.used,55,95).inside,false)});

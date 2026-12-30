const test=require('node:test'),a=require('node:assert/strict'),W=require('./model.js');
test('counterexample last free',()=>{let r=W.solve(['aaa','bb','cc','ddddd'],6,false);a.ok(r.optimal.cost<=r.greedy.cost)});
test('last line cost',()=>{let r=W.solve(['abc'],6,true);a.equal(r.optimal.cost,9);a.equal(W.solve(['abc'],6,false).optimal.cost,0)});
test('fitting',()=>{let r=W.solve(['abc','de','x'],6,true);a.deepEqual(r.greedy.lines.map(x=>x.length),[6,1]);a.deepEqual(r.optimal.lines.flatMap(x=>x.words),['abc','de','x'])});
test('ties',()=>{let r=W.solve(['a','b','c','d'],5,false);a.equal(r.optimal.cost,0);a.equal(r.greedy.cost,0)});
test('invalid',()=>{for(let w of [[],['中文'],['x'.repeat(81)]])a.throws(()=>W.solve(w,10,false));a.throws(()=>W.solve(['abc'],4,false))});

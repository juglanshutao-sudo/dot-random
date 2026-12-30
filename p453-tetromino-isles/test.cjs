const test=require('node:test'),a=require('node:assert/strict'),m=require('./core.js'),P=require('./puzzles.json');
test('independent shape recognition',()=>{for(let [x,t]of [[[0,1,2,3],'I'],[[0,1,2,6],'T'],[[0,5,10,11],'L'],[[0,1,6,7],'S'],[[0,1,5,6],null],[[0,1,5,12],null]])a.equal(m.kind(x,5),t)})
test('all unique by JS independent solver',()=>{for(let p of P){let ss=m.solve(p);a.equal(ss.length,1);a.deepEqual(ss[0],p.solution);a.ok(m.valid(p,p.solution));let b=p.solution.slice();b[b.indexOf(1)]=0;a.equal(m.valid(p,b),false)}})

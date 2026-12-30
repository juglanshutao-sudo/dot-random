const test=require('node:test'),a=require('node:assert/strict'),m=require('./core.js'),P=require('./puzzles.json');
test('distinct component counted once',()=>{let p={n:3,clues:{4:3}};a.equal(m.score(p,[1,1,0,1,0,0,0,0,0],4),3)});
test('all unique',()=>{for(let p of P){let solutions=m.solve(p);a.equal(solutions.length,1);a.deepEqual(solutions[0],p.solution);a.ok(m.valid(p,p.solution));for(let i of Object.keys(p.clues)){let a=p.solution.slice();a[i]=1;require('node:assert/strict').equal(m.valid(p,a),false)}}});

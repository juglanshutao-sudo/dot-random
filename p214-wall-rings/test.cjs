const t=require('node:test'),a=require('node:assert/strict'),m=require('./core.js');
t('cyclic run counts including zero, wrap and full',()=>{a.deepEqual(m.runs([1,1,0,1,0,0,0,1]),[1,3]);a.deepEqual(m.runs(Array(8).fill(1)),[8]);a.deepEqual(m.runs(Array(8).fill(0)),[0])})
t('four deterministic unique puzzle levels',()=>{for(let i=0;i<4;i++){let p=m.level(i),s=m.solve(p);a.equal(s.length,1);a.ok(m.check(p,s[0]).done);a.deepEqual(m.level(i),p)}})
t('reject 2x2 and disconnected and shaded clue',()=>{let p={n:3,clues:[]};a.equal(m.check(p,[1,1,0,1,1,0,0,0,0]).valid,false);a.equal(m.check(p,[1,0,0,0,0,0,0,0,1]).valid,false);p.clues=[{i:0,r:[1]}];a.equal(m.check(p,[1,0,0,0,0,0,0,0,0]).valid,false)})

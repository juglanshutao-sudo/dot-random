const t=require('node:test'),a=require('node:assert/strict'),m=require('./core.js'),P=require('./puzzles.json');
t('visibility, disconnected outside, isolated interiors',()=>{let p={n:3,clues:{4:5}};a.equal(m.view(p,Array(9).fill(0),4),5);let q={n:3,clues:{0:3}};a.equal(m.valid(q,[0,0,0,0,1,0,0,0,0]),false);a.equal(m.topology([0,1,0,1,0,1,0,1,0],3),false)})
t('unique original levels',()=>{for(let p of P){let s=m.solve(p);a.equal(s.length,1);a.deepEqual(s[0],p.solution);a.ok(m.valid(p,p.solution))}})

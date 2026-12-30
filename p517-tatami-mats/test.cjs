const t=require('node:test'),a=require('node:assert/strict'),m=require('./core.js'),P=require('./puzzles.json');
t('four corner forbidden, shape rules',()=>{a.equal(m.cornerOK([0,1,2,3],2,2),false);a.equal(m.cornerOK([0,0,2,3],2,2),true);a.equal(m.shape('+',2,2),true);a.equal(m.shape('-',2,2),false);a.equal(m.shape('|',1,2),true)})
t('all levels independently unique',()=>{for(let p of P){let s=m.solve(p);a.equal(s.length,1);a.deepEqual(s[0],p.solution);a.ok(m.valid(p,p.solution))}})

const t=require('node:test'),a=require('node:assert/strict'),c=require('./core')
t('four unique Latin inequality puzzles',()=>{for(let l of c.levels){let p=c.generate(...l),s=c.solve(p);a.equal(s.length,1);a.ok(c.inspect(p,s[0]).complete);a.ok(p.given.some(v=>!v));a.ok(p.lt.length>0)}})
t('row and inequality invalid',()=>{let p={n:2,given:[0,0,0,0],lt:[[0,1]]};a.ok(c.inspect(p,[2,1,1,2]).bad.length);a.equal(c.solve(p,[1,1,0,0]).length,0);a.deepEqual(c.solve(p)[0],[1,2,2,1])})
t('fixed clues cannot be changed',()=>{let p={n:2,given:[1,0,0,0],lt:[]};a.equal(c.solve(p,[2,0,0,0]).length,0)})

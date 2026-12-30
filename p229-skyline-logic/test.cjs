const t=require('node:test'),a=require('node:assert/strict'),m=require('./core');
t('visibility counts and directional order',()=>{a.equal(m.visible([1,5,3,4,2]),2);a.equal(m.visible([2,4,3,5,1]),3);a.equal(m.visible([5,4,3,2,1]),1)})
t('four original unique all directional clues',()=>{for(let i=0;i<4;i++){let p=m.level(i),s=m.solve(p);a.equal(s.length,1);a.ok(m.check(p,s[0]).done);a.deepEqual(p,m.level(i));a.ok(p.clues.flat().filter(Boolean).length>=4)}})
t('duplicates and wrong clue rejected',()=>{let p=m.level(0),a0=Array(p.n*p.n).fill(0);a0[0]=a0[1]=1;a.equal(m.check(p,a0).valid,false)})

const t=require('node:test'),a=require('node:assert/strict'),m=require('./core');
t('weighted row and column sums differ',()=>{a.deepEqual(m.sums(3,[1,0,1,0,1,0,0,1,1]),{rows:[4,2,5],cols:[1,5,4]})})
t('four original unique binary boards',()=>{for(let i=0;i<4;i++){let p=m.level(i),s=m.solve(p);a.equal(s.length,1);a.ok(m.check(p,s[0]).done);a.deepEqual(p,m.level(i))}})
t('zero and max weights and unknown constraints',()=>{let p={n:2,rows:[0,3],cols:[2,2]};a.deepEqual(m.solve(p),[[0,0,1,1]]);a.equal(m.check(p,[1,-1,-1,-1]).valid,false);a.equal(m.check(p,[-1,-1,-1,-1]).done,false)})

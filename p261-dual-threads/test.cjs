const t=require('node:test'),a=require('node:assert/strict'),m=require('./core');
t('four original unique dual-connected maps',()=>{for(let i=0;i<4;i++){let p=m.level(i),s=m.solve(p);a.equal(s.length,1);a.ok(m.check(p,s[0]).done);a.deepEqual(p,m.level(i));a.ok(p.givens.includes(-1))}})
t('reject monochrome 2x2 and disconnected either color',()=>{let p={n:3,givens:Array(9).fill(-1)};a.equal(m.check(p,[1,1,0,1,1,0,0,0,0]).valid,false);a.equal(m.check(p,[0,0,1,0,0,1,1,1,1]).valid,false);a.equal(m.check(p,[1,0,1,0,1,0,1,0,1]).valid,false);a.ok(m.check(p,[1,1,1,1,0,1,0,0,0]).done)})

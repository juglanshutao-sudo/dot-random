const t=require('node:test'),a=require('node:assert/strict'),c=require('./core')
t('four generated maps unique valid',()=>{for(let l of c.levels){let p=c.generate(...l),s=c.solve(p);a.equal(s.length,1);a.ok(c.valid(p,s[0]));a.equal(c.groups(p.w,p.h,s[0],1).length,1);a.equal(c.pools(p.w,p.h,s[0]).length,0)}})
t('2x2 sea and disconnected water',()=>{a.equal(c.pools(2,2,[1,1,1,1]).length,4);a.equal(c.groups(3,1,[1,2,1],1).length,2)})
t('partial constraint and clue restrictions',()=>{let p=c.generate(...c.levels[0]),s=c.solve(p)[0],a0=Array(p.w*p.h).fill(0);a0[0]=s[0];a.deepEqual(c.solve(p,a0)[0],s);a0[p.clues[0].i]=1;a.equal(c.solve(p,a0).length,0)})

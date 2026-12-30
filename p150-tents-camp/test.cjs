const t=require('node:test'),a=require('node:assert/strict'),c=require('./core')
t('four original unique tent arrangements',()=>{for(let l of c.levels){let p=c.generate(...l),s=c.solve(p);a.equal(s.length,1);a.ok(c.inspect(p,s[0]).complete);a.ok(c.matching(p,s[0]))}})
t('no diagonal touching, independent bipartite match',()=>{let p={n:3,trees:[1,7],rows:[1,0,1],cols:[1,0,1]};a.ok(c.matching(p,[0,8]));a.equal(c.matching({n:4,trees:[1,15]},[0,2]),false);let q={n:3,trees:[1,3],rows:[1,1,0],cols:[1,1,0]};a.ok(c.inspect(q,[0,4]).conflict.length)})
t('partial and grass constraints',()=>{let p=c.generate(...c.levels[0]),s=c.solve(p)[0];a.deepEqual(c.solve(p,[s[0]])[0],s);a.equal(c.solve(p,[],[s[0]]).length,0)})

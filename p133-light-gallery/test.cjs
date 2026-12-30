const t=require('node:test'),a=require('node:assert/strict'),c=require('./core')
t('all originals unique',()=>{c.patterns.forEach((r,i)=>{let p=c.generate(r,c.seeds[i]),s=c.solve(p);a.equal(s.length,1);a.ok(c.inspect(p,s[0]).complete)})})
t('ray stops at wall and conflict',()=>{let p=c.structure(['.#.','...']);a.ok(!p.ray[0].includes(2));p.walls=p.walls.map(x=>({...x,target:1}));a.ok(c.inspect(p,[3,4]).conflict.length);a.equal(c.inspect(p,[0]).complete,false)})
t('known partial extension',()=>{let p=c.generate(c.patterns[0],13),s=c.solve(p)[0];a.deepEqual(c.solve(p,[s[0]])[0],s)})

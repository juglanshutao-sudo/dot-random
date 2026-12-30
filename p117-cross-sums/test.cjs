const t=require('node:test'),a=require('node:assert/strict'),c=require('./core')
t('all originals unique and horizontal/vertical distinct sums',()=>{c.patterns.forEach((p,i)=>{let k=c.generate(p,c.seeds[i]),sol=c.enumerate(k);a.equal(sol.length,1);a.ok(k.runs.every(r=>r.cells.length>=2&&c.possible(r,sol[0])));a.ok(k.ids.every(i=>k.runs.filter(r=>r.cells.includes(i)).length===2))})})
t('reject repeated and impossible',()=>{let r={cells:[1,2],sum:4};a.equal(c.possible(r,{1:2,2:2}),false);a.equal(c.possible(r,{1:8}),false);a.ok(c.possible(r,{1:1,2:3}))})
t('partial search and invalid coordinates',()=>{let p=c.generate(c.patterns[0],19),s=c.enumerate(p)[0];a.equal(c.enumerate(p,{999:1}).length,0);a.deepEqual(c.enumerate(p,{[p.ids[0]]:s[p.ids[0]]})[0],s)})

const t=require('node:test'),a=require('node:assert/strict'),c=require('./core');
t('axial cardinalities',()=>{a.equal(c.grid(1).length,6);a.equal(c.grid(3).length,36);a.equal(c.near({q:0,r:0},{q:1,r:-1}),true);a.equal(c.near({q:0,r:0},{q:1,r:1}),false)});
t('unique complete original matching',()=>{for(let l of c.levels){let b=c.generate(...l).cells,s=c.enumerate(b);a.equal(s.length,1);a.equal(s[0].flat().length,b.length);a.equal(new Set(s[0].flat()).size,b.length);a.ok(s[0].every(([i,j])=>c.near(b[i],b[j])&&b[i].v+b[j].v===5))}});
t('invalid fixed pairs rejected',()=>{let b=c.generate(...c.levels[1]).cells;a.equal(c.enumerate(b,2,[[0,0]]).length,0)})

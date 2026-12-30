const t=require('node:test'),a=require('node:assert/strict'),c=require('./core');
t('each pair once and uniqueness',()=>{for(let l of c.levels){let p=c.generate(...l),s=c.enumerate(p);a.equal(s.length,1);a.equal(s[0].flat().length,p.w*p.h);a.equal(new Set(s[0].flat()).size,p.w*p.h);a.deepEqual(s[0].map(([i,j])=>c.key(p.nums[i],p.nums[j])).sort(),c.inventory(p.n).sort())}});
t('rectangular adjacency boundary',()=>{a.equal(c.adjacent(4,3,4),false);a.equal(c.adjacent(4,3,7),true)})
t('invalid pair rejected',()=>{let p=c.generate(...c.levels[0]);a.equal(c.enumerate(p,2,[[0,5]]).length,0);a.equal(c.enumerate(p,2,[[0,1],[0,4]]).length,0)})

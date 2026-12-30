const t=require('node:test'),a=require('node:assert/strict'),c=require('./core')
t('four unique acyclic solutions and vertex exact counts',()=>{for(let l of c.levels){let p=c.generate(...l),s=c.solve(p);a.equal(s.length,1);a.ok(c.inspect(p,s[0]).complete);a.ok(p.clues.some(v=>v===null));a.ok(p.clues.some(v=>v!==null))}})
t('closed diamond detected',()=>{let p={n:2,clues:Array(9).fill(null)},r=c.inspect(p,[2,1,1,2]);a.ok(r.cycles.length>0);a.equal(c.solve(p,[2,1,1,2]).length,0);a.ok(c.inspect(p,[1,1,1,1]).complete)})
t('contradictory vertex degree rejected',()=>{let p={n:2,clues:[0,...Array(8).fill(null)]};a.ok(c.inspect(p,[1,0,0,0]).bad.includes(0))})

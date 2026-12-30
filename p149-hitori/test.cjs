const t=require('node:test'),a=require('node:assert/strict'),c=require('./core')
t('all four originals unique',()=>{for(let l of c.levels){let p=c.generate(...l),s=c.solve(p);a.equal(s.length,1);a.ok(c.inspect(p,s[0]).complete)}})
t('duplicate and adjacent black rejection',()=>{let p=c.structure(2,[1,1,2,2]);a.ok(c.inspect(p,[0,0,0,0]).left.length);a.ok(c.inspect(p,[1,1,0,0]).touch.length);a.equal(c.connected(2,new Set([1,2])),false)})
t('partial solve and forced contradiction',()=>{let p=c.generate(...c.levels[0]),s=c.solve(p)[0],z=Array(p.n*p.n).fill(0);z[0]=s[0];a.deepEqual(c.solve(p,z)[0],s);let [i,j]=p.dup[0];z[i]=z[j]=2;a.equal(c.solve(p,z).length,0)})

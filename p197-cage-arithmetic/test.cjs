const t=require('node:test'),a=require('node:assert/strict'),m=require('./core.js');
t('4 unique deterministic arithmetic lattices',()=>{for(let i=0;i<4;i++){let p=m.level(i),s=m.solve(p);a.equal(s.length,1);a.equal(m.check(p,s[0]).done,true);a.deepEqual(m.level(i),p);a.equal(p.cages.flatMap(c=>c.cells).length,p.n*p.n)}})
t('two-cell subtraction and division unordered',()=>{a.ok(m.match('-',3,[4,1]));a.ok(m.match('-',3,[1,4]));a.ok(m.match('/',2,[2,4]));a.ok(m.match('/',2,[4,2]));a.ok(!m.match('/',2,[3,5]));a.ok(!m.match('-',2,[3,2,1]))});
t('same row duplicate and impossible cage rejected',()=>{let p=m.level(0),v=Array(p.n*p.n).fill(0);v[0]=v[1]=1;a.equal(m.check(p,v).valid,false);a.equal(m.solve(p,v).length,0)})

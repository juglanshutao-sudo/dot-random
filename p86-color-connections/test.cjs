const t=require('node:test'),a=require('node:assert/strict'),c=require('./core')
t('all levels and 80 deterministic seeds cover exactly',()=>{for(let [n,s,k] of [...c.levels,...Array.from({length:80},(_,i)=>[6,i,6])]){let p=c.make(n,s,k);a.equal(c.valid(n,c.endpoints(p),p,true),true);a.deepEqual(p,c.make(n,s,k));a.ok(p.every(x=>x.length>=3))}})
t('reject gaps/cross/foreign endpoint',()=>{let e=[[0,2],[3,5],[6,8]];a.ok(c.valid(3,e,[[0,1,2],[3,4,5],[6,7,8]],true));a.equal(c.valid(3,e,[[0,2],[3,4,5],[6,7,8]],true),false);a.equal(c.valid(3,e,[[0,1,2],[3,4,5],[6,7]],true),false);a.equal(c.valid(3,e,[[0,3],[],[]]),false)})
t('no wrap',()=>a.equal(c.adjacent(5,4,5),false))

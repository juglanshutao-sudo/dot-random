const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('一步精确',()=>{let z=M.run(1,100,1);a.deepEqual(z.rows.map(r=>r.p),[.5,.5])});
t('二步精确',()=>a.deepEqual(M.run(2,100,1).rows.map(r=>r.p),[.25,.5,.25]));
t('奇偶支撑及计数',()=>{let z=M.run(17,1000,0);a.ok(z.rows.every(r=>(r.x+17)%2===0));a.equal(z.rows.reduce((s,r)=>s+r.count,0),1000)});
t('概率和及尾部',()=>{for(let n of [1,2,17,256]){let z=M.run(n,100,1);a.ok(Math.abs(z.sumP-1)<1e-13);a.ok(Math.abs(z.sumG+z.tail-1)<1e-12);a.ok(z.tail>0)}});
t('种子重复与差异',()=>{a.deepEqual(M.run(20,100,0),M.run(20,100,0));a.notDeepEqual(M.run(20,100,0).rows,M.run(20,100,1).rows)});
t('拒绝输入',()=>{a.throws(()=>M.run(0,100,1));a.throws(()=>M.run(1,0,1));a.throws(()=>M.run(1,100,-1))});

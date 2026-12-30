const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('三形态加速度关系',()=>{let z=M.solve(30,1,1,1,1);a.ok(z.rows[0].acc>z.rows[1].acc&&z.rows[1].acc>z.rows[2].acc)});
t('水平无加速',()=>{let z=M.solve(0,0,1,1,1);a.ok(z.rows.every(r=>r.acc===0&&r.friction===0&&r.valid))});
t('45°环临界',()=>{let z=M.solve(45,.5,1,1,1);a.equal(z.rows[2].required,.5);a.equal(z.rows[2].valid,true);a.equal(M.solve(45,.49999999999999994,1,1,1).rows[2].valid,false)});
t('零摩擦非水平',()=>a.ok(M.solve(30,0,1,1,1).rows.every(r=>!r.valid)));
t('能量',()=>{let z=M.solve(30,1,2,.4,3);for(let r of z.rows){a.ok(Math.abs(r.trans+r.rot-z.energy)<1e-12);a.ok(Math.abs(r.friction-r.k*z.m*r.acc)<1e-12)}});
t('非法',()=>{a.throws(()=>M.solve(90,1,1,1,1));a.throws(()=>M.solve(1,-1,1,1,1))});

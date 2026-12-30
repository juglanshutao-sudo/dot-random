const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('同材零应力',()=>{let z=M.solve(100,100,10,20,12,12,100,1);a.equal(z.s1,0);a.equal(z.s2,0)});
t('对称约束',()=>{let z=M.solve(100,100,10,10,10,20,100,1);a.ok(Math.abs(z.s1-50)<1e-10);a.ok(Math.abs(z.s2+50)<1e-10);a.ok(Math.abs(z.delta-1.5)<1e-10)});
t('总轴力',()=>{let z=M.solve(200,70,5,90,12,23,100,1);a.ok(Math.abs(z.F1+z.F2)<1e-8);a.ok(Math.abs(z.e1+z.s1/200000-z.eps)<1e-12)});
t('降温应力反向',()=>{let z=M.solve(200,70,5,90,12,23,-100,1);a.ok(z.s1<0&&z.s2>0)});
t('零温差',()=>{let z=M.solve(1,500,.01,1e6,0,100,0,100);a.equal(z.delta,0);a.equal(z.s1,0)});
t('非法输入',()=>{a.throws(()=>M.solve(0,100,10,10,10,20,100,1));a.throws(()=>M.solve(100,100,-1,10,10,20,100,1))});
t('规范十进制相邻膨胀系数',()=>{let z=M.solve(100,100,10,10,.1,.10000000000000002,100,3);a.ok(Math.abs(z.s1/1e-16-1)<1e-14);a.ok(Math.abs(z.s2/(-1e-16)-1)<1e-14)});
t('正负共同应变抵消',()=>{let z=M.solve(3,1,1,1,.1,-.3,100,1);a.equal(z.eps,0);a.equal(z.delta,0)});

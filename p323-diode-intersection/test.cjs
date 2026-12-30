const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('KVL',()=>{let z=M.solve(5,1000,1e-12,.05);a.ok(Math.abs(z.v+z.i*1000-5)<1e-12)});
t('零源',()=>{let z=M.solve(0,1000,1e-12,.05);a.equal(z.v,0);a.equal(z.i,0)});
t('反向',()=>{let z=M.solve(-5,1000,1e-12,.05);a.ok(z.i<0&&z.i>=-1e-12&&z.v>=-5)});
t('很小电源',()=>{let z=M.solve(1e-9,1e6,1e-3,.01);a.ok(Math.abs(z.v+z.i*1e6-1e-9)<1e-20)});
t('大指数源上界',()=>{let z=M.solve(20,.1,1e-15,.01);a.ok(Number.isFinite(z.i)&&Math.abs(z.v+z.i*.1-20)<1e-10)});
t('非法输入',()=>{a.throws(()=>M.solve(1,0,1e-12,.05));a.throws(()=>M.solve(1,10,0,.05));a.throws(()=>M.solve(1,10,1e-12,0))});

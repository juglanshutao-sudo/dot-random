const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('相同RC系数',()=>{let z=M.solve(1,1,1000,1000,0);a.ok(Math.abs(z.b-.003)<1e-15);a.ok(Math.abs(z.a-1e-6)<1e-18);a.equal(z.mag,1)});
t('极点乘积',()=>{let z=M.solve(10,80,30,500,100);a.ok(Math.abs(z.tSlow*z.tFast/z.a-1)<1e-12);a.ok(Math.abs((z.tSlow+z.tFast)/z.b-1)<1e-12)});
t('复数验证',()=>{let z=M.solve(1,1,1000,1000,1000/(2*Math.PI));a.ok(Math.abs(z.mag-1/3)<1e-14);a.ok(Math.abs(z.phase+90)<1e-12)});
t('分离极点',()=>{let z=M.solve(.001,1e6,.001,1e6,1e9);a.ok(z.tFast>0&&z.tSlow>z.tFast&&z.mag>0&&z.phase<0)});
t('单调衰减',()=>{let a1=M.solve(1,1,10,10,10),a2=M.solve(1,1,10,10,10000);a.ok(a2.mag<a1.mag&&a2.phase<a1.phase)});
t('非法输入',()=>{a.throws(()=>M.solve(0,1,10,10,10));a.throws(()=>M.solve(1,1,10,10,-1))});

const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('匹配',()=>{let z=M.solve(100,100,2);a.equal(z.r,0);a.equal(z.t,1);a.equal(z.T,1)});
t('高阻抗透射压可大于入射',()=>{let z=M.solve(100,300,2);a.equal(z.r,.5);a.equal(z.t,1.5);a.equal(z.R,.25);a.equal(z.T,.75)});
t('低阻抗反相',()=>{let z=M.solve(300,100,2);a.equal(z.r,-.5);a.equal(z.t,.5)});
t('界面守恒',()=>{let z=M.solve(200,700,3);a.ok(Math.abs(z.pi+z.pr-z.pt)<1e-14);a.ok(Math.abs(z.vi+z.vr-z.vt)<1e-14);a.ok(Math.abs(z.R+z.T-1)<1e-14)});
t('相邻阻抗',()=>{let z=M.solve(1,1.0000000000000002,1);a.ok(Math.abs(z.r/1e-16-1)<1e-14)});
t('非法',()=>{a.throws(()=>M.solve(0,1,1));a.throws(()=>M.solve(1,1,-1))});

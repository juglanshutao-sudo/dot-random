const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('等质量弹性交换',()=>{let z=M.solve(1,1,3,1,1);a.equal(z.v1,1);a.equal(z.v2,3);a.equal(z.loss,0)});
t('完全非弹',()=>{let z=M.solve(2,3,5,-1,0);a.equal(z.v1,1.4);a.equal(z.v2,1.4)});
t('未接近',()=>{let z=M.solve(1,2,-1,3,.5);a.equal(z.state,'no collision');a.equal(z.v1,-1);a.equal(z.v2,3);a.equal(z.loss,0)});
t('动量与恢复',()=>{let z=M.solve(2,3,5,-1,.7);a.ok(Math.abs(z.Pafter-z.Pbefore)<1e-12);a.ok(Math.abs((z.v2-z.v1)/(5+1)-.7)<1e-14);a.ok(Math.abs(z.Ebefore-z.Eafter-z.loss)<1e-12)});
t('相邻速度',()=>{let z=M.solve(1,1,.10000000000000002,.1,.5);a.ok(z.state==='collision'&&z.loss>0);a.ok(Math.abs(z.relative/2e-17-1)<1e-14)});
t('非法',()=>{a.throws(()=>M.solve(0,1,1,2,.5));a.throws(()=>M.solve(1,1,2,1,1.1))});

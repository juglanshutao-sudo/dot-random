const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('同质量同弹簧',()=>{let z=M.solve(1,1,1,1,1);a.ok(Math.abs(z.modes[0].lambda-1)<1e-14);a.ok(Math.abs(z.modes[1].lambda-3)<1e-14);a.ok(z.modes[0].shape[0]*z.modes[0].shape[1]>0);a.ok(z.modes[1].shape[0]*z.modes[1].shape[1]<0)});
t('刚体平移',()=>{let z=M.solve(2,3,0,4,0);a.equal(z.modes[0].lambda,0);a.ok(Math.abs(z.modes[0].shape[0]-z.modes[0].shape[1])<1e-14)});
t('重复根',()=>{let z=M.solve(.1,.3,.2,0,.6);a.equal(z.degenerate,true);a.equal(z.modes[0].lambda,z.modes[1].lambda)});
t('近重复根',()=>a.equal(M.solve(.1,.3,.2,0,.6000000000000001).degenerate,false));
t('特征残差',()=>{let z=M.solve(2,4,3,5,6);for(let m of z.modes){let [x,y]=m.shape; a.ok(Math.abs(8*x-5*y-m.lambda*2*x)<1e-12);a.ok(Math.abs(11*y-5*x-m.lambda*4*y)<1e-12)}});
t('非法',()=>{a.throws(()=>M.solve(0,1,1,1,1));a.throws(()=>M.solve(1,1,-1,1,1))});

const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('双开基频',()=>a.equal(M.solve(1,340,'oo',1,0).f,170));
t('单闭基频及第三谐波',()=>{a.equal(M.solve(1,340,'co',1,0).f,85);a.equal(M.solve(1,340,'co',2,0).f,255)});
t('双闭基频',()=>a.equal(M.solve(1,340,'cc',1,0).f,170));
t('压力边界',()=>{for(let mode of ['oo','cc','co']){let z=M.solve(1,340,mode,3,0);a.equal(M.shape(z,0).p,mode==='oo'?0:1);if(mode!=='cc')a.equal(M.shape(z,1).p,0)}});
t('位移边界',()=>{for(let mode of ['cc','co'])a.equal(M.shape(M.solve(1,340,mode,3,90),0).u,0)});
t('输入拒绝',()=>{a.throws(()=>M.solve(0,340,'oo',1,0));a.throws(()=>M.solve(1,340,'co',0,0));a.throws(()=>M.solve(1,340,'xx',1,0))});
t('声压与位移空间导数负号',()=>{for(let m of ['oo','cc','co']){let z=M.solve(1,340,m,2,0),x=.23,h=1e-6;let dp=-(M.shape(z,x+h).u-M.shape(z,x-h).u)/(2*h*z.kL);a.ok(Math.abs(dp-M.shape(z,x).p)<1e-8)}});

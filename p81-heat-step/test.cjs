const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js');
const near=(x,y,k=1e-10)=>a.ok(Math.abs(x-y)<k*Math.max(1,Math.abs(y)),x+' vs '+y);
t('one FTCS sine step and boundary',()=>{let d=m.run({N:16,r:.25,T:.25/256,eps:0});a.equal(d.frames.length,2);near(d.frames[1].u[8],1-4*.25*Math.sin(Math.PI/32)**2);a.equal(d.frames[1].u[0],0);a.equal(d.frames[1].u[16],0)});
t('same final T and shortened last step',()=>{let d=m.run({N:16,r:.4,T:.03,eps:0});near(d.frames.at(-1).t,.03);a.ok(d.frames.at(-1).dt<d.dt)});
t('finite-grid vs universal limit',()=>{let d=m.run({N:8,r:.51,T:.05,eps:1e-6});a.ok(d.gmax<1);a.ok(m.run({N:64,r:.51,T:.05,eps:1e-6}).gmax>1)});
t('converges to analytic sine, stable',()=>{let p={N:16,r:.25,T:.06,eps:0};a.ok(m.run({...p,N:32}).frames.at(-1).rmse<m.run(p).frames.at(-1).rmse)});
t('unstable mode growth and sign',()=>{let d=m.run({N:64,r:.65,T:.1,eps:1e-6});a.ok(d.frames.at(-1).rmse>100);a.ok(d.frames.at(-1).u.some(x=>x<0))});
t('validation',()=>{for(const patch of [{N:''},{r:1},{T:0},{eps:-1}])a.throws(()=>m.run({...{N:16,r:.25,T:.05,eps:0},...patch}))});
t('RMSE near worst permitted instability remains finite',()=>{let d=m.run({N:64,r:.8,T:.1,eps:.01});a.ok(d.frames.every(f=>Number.isFinite(f.rmse)));a.ok(d.frames.at(-1).rmse>1e160)});

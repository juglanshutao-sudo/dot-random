const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js'),p={N:32,C:.8,T:2,k:2,eps:0};
const near=(x,y,k=1e-10)=>a.ok(Math.abs(x-y)<k*Math.max(1,Math.abs(y)),x+' != '+y);
t('first step zero velocity and boundary',()=>{let d=m.run(p),s=Math.sin(2*Math.PI/64);near(d.frames[1].u[8],1-2*d.C**2*s*s);a.equal(d.frames[1].u[0],0);a.equal(d.frames[1].u[32],0)});
t('CFL 1 exact grid station wave',()=>{let d=m.run({...p,C:1,T:2,eps:1e-6});a.ok(d.frames.every(x=>x.rmse<1e-10))});
t('adjust uniform step to common final time',()=>{let d=m.run({...p,C:.93,T:1.23});near(d.frames.at(-1).t,1.23);a.ok(d.C<=.93+1e-12)});
t('dispersion and refinement',()=>{let d=m.run({...p,N:16,k:3,C:.5}),e=m.run({...p,N:32,k:3,C:.5});a.ok(d.ratio<1);a.ok(e.ratio>d.ratio);a.ok(e.frames.reduce((a,x)=>Math.max(a,x.rmse),0)<d.frames.reduce((a,x)=>Math.max(a,x.rmse),0))});
t('unstable high mode finite at worst range',()=>{let d=m.run({N:64,C:1.2,T:4,k:2,eps:.01});a.ok(d.C>d.limit);a.ok(d.frames.at(-1).rmse>100);a.ok(d.frames.every(x=>Number.isFinite(x.rmse)))});
t('invalid inputs',()=>{for(let q of [{N:7},{k:32},{C:''},{eps:-1},{T:0}])a.throws(()=>m.run({...p,...q}))});

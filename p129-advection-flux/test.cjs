const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js'),p={N:32,C:.5,T:1,shape:'square'};
const near=(x,y,e=1e-9)=>a.ok(Math.abs(x-y)<e*Math.max(1,Math.abs(y)),x+' != '+y);
t('CFL1 exact translation both profiles',()=>{for(let shape of ['square','gauss']){let d=m.run({...p,C:1,T:1,shape});let z=d.frames.at(-1);near(z.up.L1,0);near(z.lw.L1,0)}});
t('periodic square cell average mass and fractional shift',()=>{let d=m.run({...p,N:19,T:.23});near(d.initialMass,.3);near(d.frames.at(-1).exact.reduce((s,x)=>s+x,0)/19,.3)});
t('mass conserved stable both schemes',()=>{let d=m.run({...p,shape:'gauss'});for(let z of d.frames){near(z.up.mass,d.initialMass);near(z.lw.mass,d.initialMass)}});
t('square produces overshoot only LW under stable condition',()=>{let d=m.run(p);a.ok(d.frames.some(z=>z.lw.over>.01));a.ok(d.frames.every(z=>z.up.over<1e-12&&z.up.under<1e-12))});
t('smooth LW improves vs upwind',()=>{let d=m.run({...p,shape:'gauss',N:64,T:1});a.ok(d.frames.at(-1).lw.L1<d.frames.at(-1).up.L1)});
t('same final T and step limits',()=>{let d=m.run({...p,C:.93,T:.37});near(d.frames.at(-1).t,.37);a.ok(d.C<=.93+1e-12)});
t('unstable but finite and illegal rejected',()=>{let d=m.run({...p,N:128,C:1.1,T:2});a.ok(d.frames.at(-1).lw.L1>100);a.ok(d.frames.every(z=>Number.isFinite(z.lw.L1)));for(let q of [{N:0},{C:''},{T:0},{shape:'x'}])a.throws(()=>m.run({...p,...q}))});

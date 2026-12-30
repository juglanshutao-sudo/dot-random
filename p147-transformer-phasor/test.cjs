const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js'),p={N1:100,N2:50,V:100,phase:0,R:6,X:8,mode:'load'};
const near=(x,y)=>a.ok(Math.abs(x-y)<1e-9*Math.max(1,Math.abs(y)),x+' != '+y);
t('turn ratio and impedance reflection',()=>{let d=m.solve(p);near(d.ratio,2);near(d.V2.r,50);near(d.Zin.r,24);near(d.Zin.i,32);near(d.I2.r,3);near(d.I2.i,-4);near(d.I1.r,1.5);near(d.I1.i,-2)});
t('complex power balance and inductive sign',()=>{let d=m.solve({...p,phase:30});near(d.S1.r,150);near(d.S1.i,200);near(d.S2.r,d.S1.r);near(d.S2.i,d.S1.i)});
t('capacitive load and pure reactive',()=>{let d=m.solve({...p,R:0,X:-10});near(d.S1.r,0);a.ok(d.S1.i<0);a.ok(d.I1.i>0)});
t('open ideal and zero supply',()=>{let d=m.solve({...p,mode:'open'});a.equal(d.Zin,null);near(d.I1.r,0);near(d.V2.r,50);d=m.solve({...p,V:0});near(d.S1.r,0);near(d.I2.i,0)});
t('step-up',()=>{let d=m.solve({...p,N1:50,N2:100});near(d.V2.r,200);near(d.I1.r,d.I2.r*2)});
t('invalid short, turns or bounds',()=>{for(let q of [{N1:0},{N2:.5},{R:0,X:0},{X:''},{V:-1}])a.throws(()=>m.solve({...p,...q}))});

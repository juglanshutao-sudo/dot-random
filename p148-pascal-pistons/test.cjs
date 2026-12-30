const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js'),p={A1:10,A2:50,F1:100,s1:10};
const near=(x,y)=>a.ok(Math.abs(x-y)<1e-9*Math.max(1,Math.abs(y)),x+' != '+y);
t('area ratio force and inverse travel',()=>{let d=m.solve(p);near(d.ratio,5);near(d.F2,500);near(d.s2,2);near(d.pressure,100000)});
t('volume and work conservation',()=>{let d=m.solve(p);near(d.volume,100);near(d.work1,10);near(d.work2,10);near(d.volumeResidual,0);near(d.workResidual,0)});
t('reverse area makes larger movement weaker force',()=>{let d=m.solve({...p,A1:50,A2:10});near(d.F2,20);near(d.s2,50)});
t('equal pistons identity',()=>{let d=m.solve({...p,A2:10});near(d.F2,p.F1);near(d.s2,p.s1)});
t('zero travel and zero force independent',()=>{let d=m.solve({...p,s1:0});near(d.work1,0);near(d.F2,500);d=m.solve({...p,F1:0});near(d.pressure,0);near(d.s2,2);near(d.work2,0)});
t('invalid inputs',()=>{for(let q of [{A1:0},{A2:''},{F1:-1},{s1:51}])a.throws(()=>m.solve({...p,...q}))});

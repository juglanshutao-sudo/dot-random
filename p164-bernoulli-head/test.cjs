const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js'),p={Q:10,rho:1000,g:9.81,p1:150,D1:.2,D2:.1,D3:.2,z1:0,z2:0,z3:0};
const near=(x,y,e=1e-9)=>a.ok(Math.abs(x-y)<e*Math.max(1,Math.abs(y)),x+' != '+y);
t('constriction doubles diameter ratio squared velocity',()=>{let d=m.solve(p),[s1,s2,s3]=d.stations;near(s2.v/s1.v,4);a.ok(s2.P<s1.P);near(s3.P,s1.P)});
t('flow and energy head invariant',()=>{let d=m.solve({...p,z2:2,z3:-1});for(let x of d.samples){near(x.A*x.v,.01);near(x.H,d.H)}});
t('hydrostatic limit zero flow',()=>{let d=m.solve({...p,Q:0,z2:2});near(d.stations[1].P,150-1000*9.81*2/1000);near(d.stations[1].velocityHead,0)});
t('pressure head plus velocity head equals EGL',()=>{let d=m.solve(p);for(let x of d.samples)near(x.HGL+x.velocityHead,d.H)});
t('unphysical absolute pressure flagged',()=>{let d=m.solve({...p,Q:50,D2:.02,p1:100});a.equal(d.admissible,false);a.ok(d.stations[1].P<0)});
t('invalid ranges',()=>{for(let q of [{D1:0},{Q:-1},{rho:''},{p1:0},{g:0}])a.throws(()=>m.solve({...p,...q}))});

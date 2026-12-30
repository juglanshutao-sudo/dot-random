const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js'),p={angle:45,dt:.1,T:10};
const near=(x,y,k=1e-8)=>a.ok(Math.abs(x-y)<k*Math.max(1,Math.abs(y)),x+' != '+y);
t('explicit vs semi-implicit first step',()=>{let d=m.run({...p,T:.1}),q=Math.PI/4,w=-.1*Math.sin(q);near(d.series.euler[1].q,q);near(d.series.euler[1].w,w);near(d.series.semi[1].q,q+.1*w);near(d.series.semi[1].w,w)});
t('all methods shared final t',()=>{let d=m.run({...p,T:10.03});for(let s of Object.values(d.series))near(s.at(-1).t,10.03)});
t('all zero initial energy stationary',()=>{let d=m.run({...p,angle:0});for(let s of Object.values(d.series)){a.ok(s.every(x=>x.q===0&&x.w===0&&x.E===0));a.equal(s[0].rel,null)}});
t('small angle RK4 approximately analytic within short horizon',()=>{let d=m.run({angle:1,dt:.005,T:1});near(d.series.rk4.at(-1).q,Math.PI/180*Math.cos(1),1e-6)});
t('RK4 energy and semi bounded versus Euler drift',()=>{let d=m.run({angle:45,dt:.1,T:80});a.ok(d.stats.euler.maxAbs>d.stats.semi.maxAbs);a.ok(d.stats.semi.maxAbs>d.stats.rk4.maxAbs)});
t('invalid inputs',()=>{for(let patch of [{angle:171},{dt:' '},{T:0},{dt:.001}])a.throws(()=>m.run({...p,...patch}))});

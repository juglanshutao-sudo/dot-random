const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js'),p={L:3,b:2,h:0,angle:90,rho:1000,g:9.81};
const near=(x,y)=>a.ok(Math.abs(x-y)<1e-9*Math.max(1,Math.abs(y)),x+' != '+y);
t('vertical surface at free surface',()=>{let d=m.solve(p);near(d.F,88290);near(d.cp,2);near(d.cpDepth,2);near(d.topMoment,176580)});
t('full submerged trapezoid',()=>{let d=m.solve({...p,h:2});near(d.F,1000*9.81*6*3.5);near(d.cp,1.5+9/(12*3.5));near(d.wet,3)});
t('partial submerged triangular load',()=>{let d=m.solve({...p,h:-1});near(d.start,1);near(d.wet,2);near(d.F,39240);near(d.cp,1+4/3)});
t('horizontal and dry cases',()=>{let d=m.solve({...p,angle:0,h:2});near(d.cp,1.5);near(d.cpDepth,2);near(d.F,117720);for(let p0 of [{...p,angle:0,h:0},{...p,h:-3},{...p,h:-3.1}]){let z=m.solve(p0);a.equal(z.F,0);a.equal(z.cp,null)}});
t('inclined numerical quadrature independent',()=>{for(const p0 of [{...p,angle:36,h:-.4},{...p,angle:15,h:5}]){let d=m.solve(p0),F=0,M=0,n=10000,ds=p0.L/n;for(let i=0;i<n;i++){let x=(i+.5)*ds,pressure=Math.max(0,p0.h+x*Math.sin(p0.angle*Math.PI/180))*p0.rho*p0.g;F+=pressure*p0.b*ds;M+=pressure*p0.b*ds*x}a.ok(Math.abs(F-d.F)<.01);a.ok(Math.abs(M/F-d.cp)<1e-7)}});
t('invalid parameters',()=>{for(let patch of [{L:0},{b:''},{angle:91},{rho:0},{g:0}])a.throws(()=>m.solve({...p,...patch}))});

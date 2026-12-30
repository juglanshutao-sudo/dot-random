const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js'),p={mode:'inv',Ri:10,Rf:20,lo:-5,hi:5,offset:0,A:4};
const near=(x,y)=>a.ok(Math.abs(x-y)<1e-10*Math.max(1,Math.abs(y)),x+' != '+y);
t('inverting linear gain and KCL',()=>{let d=m.solve(p),x=d.atVin(1);near(d.gain,-2);near(x.out,-2);near(x.minus,0);near(x.plus,0);a.equal(x.state,'线性')});
t('inverting saturation breaks virtual short',()=>{let d=m.solve(p),x=d.atVin(4);near(x.out,-5);near(x.target,-8);near(x.minus,1);a.equal(x.state,'下限饱和')});
t('noninverting positive gain and saturated feedback divider',()=>{let d=m.solve({...p,mode:'non'});near(d.gain,3);let x=d.atVin(2);near(x.out,5);near(x.minus,5/3);near(x.plus,2);a.equal(x.state,'上限饱和')});
t('rail boundary exact and asymmetric limits',()=>{let d=m.solve({...p,lo:-3,hi:5});a.equal(d.atVin(1.5).state,'线性边界');near(d.atVin(-10).out,5);near(d.atVin(10).out,-3)});
t('zero amplitude and period sampling',()=>{let d=m.solve({...p,A:0,offset:1});a.ok(d.wave.every(x=>x.vin===1&&x.out===-2));near(d.at(.25).vin,1)});
t('invalid ranges',()=>{for(let patch of [{Ri:0},{Rf:''},{lo:1},{hi:0},{A:-1},{mode:'x'}])a.throws(()=>m.solve({...p,...patch}))});

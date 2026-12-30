const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js'),p={Vs:5,R1:100,R2:100,R3:100,R4:100,pct:1};
const near=(x,y,e=1e-10)=>a.ok(Math.abs(x-y)<e*Math.max(1,Math.abs(y)),x+' != '+y);
t('balanced symmetric baseline',()=>{let d=m.solve(p);near(d.base,0);near(d.balance,100);near(d.at(0).vl,2.5);near(d.at(0).vr,2.5)});
t('positive R4 change negative output',()=>{let d=m.solve(p),x=d.at(1);near(x.r4,101);near(x.out,2.5-5*101/201);near(x.delta,-5*100/(200*201));near(x.linear,-.0125)});
t('general ratio balance',()=>{let d=m.solve({...p,R1:120,R2:80,R3:300,R4:200});near(d.base,0);near(d.balance,200)});
t('analytic derivative central check',()=>{let d=m.solve({...p,R4:170});let h=.0001;near((d.at(h).delta-d.at(-h).delta)/(2*h/100*170),d.sensitivity)});
t('zero supply no output',()=>{let d=m.solve({...p,Vs:0});near(d.at(100).out,0);near(d.sensitivity,0)});
t('invalid values',()=>{for(let q of [{R1:0},{Vs:-1},{pct:-101},{R4:''}])a.throws(()=>m.solve({...p,...q}));a.throws(()=>m.solve(p).at(-51))});
t('balance status tolerates only machine-scale ratio error',()=>{let q={...p,R1:3,R2:7.9,R3:7,R4:7.9*7/3};a.equal(m.solve(q).balanced,true);a.equal(m.solve({...q,R4:q.R4+1e-10}).balanced,false);a.equal(m.solve({...q,Vs:0,R4:q.R4+1e-10}).balanced,false)});

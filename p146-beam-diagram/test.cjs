const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js'),p=(x,P)=>({type:'point',a:x,b:x,w:P}),u=(a,b,w)=>({type:'udl',a,b,w});
const near=(x,y)=>a.ok(Math.abs(x-y)<1e-9*Math.max(1,Math.abs(y)),x+' != '+y);
t('central point load reactions and jump',()=>{let d=m.solve(6,[p(3,12)]);near(d.RA,6);near(d.RB,6);near(d.at(3,'left').V,6);near(d.at(3,'right').V,-6);near(d.at(3).M,18);near(d.maxM.value,18)});
t('uniform full length load',()=>{let d=m.solve(8,[u(0,8,4)]);near(d.RA,16);near(d.at(4).V,0);near(d.at(4).M,32);near(d.maxM.x,4)});
t('mixed distributed and point loads',()=>{let d=m.solve(10,[u(1,4,5),p(7,10)]);near(d.RB,10.75);near(d.RA,14.25);near(d.at(10,'left').M,0);near(d.at(10,'right').V,0)});
t('endpoint loads exactly balanced locally',()=>{let d=m.solve(10,[p(0,10),p(10,3)]);near(d.RA,10);near(d.RB,3);near(d.at(0,'right').V,0);near(d.at(10,'left').V,0)});
t('upward forces reverse bending',()=>{let d=m.solve(6,[p(3,-12)]);near(d.minM.value,-18);near(d.maxM.value,0)});
t('invalid geometry',()=>{for(let a0 of [[p(11,2)],[u(3,2,5)],[p(1,'')]])a.throws(()=>m.solve(10,a0));a.throws(()=>m.solve(0,[]))});

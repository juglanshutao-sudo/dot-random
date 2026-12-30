const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js');
const p=(L,D,d,G,T)=>({L,D,d,G,T}),near=(x,y)=>a.ok(Math.abs(x-y)<1e-8*Math.max(1,Math.abs(y)),x+' != '+y);
t('single solid shaft',()=>{let s=m.solve([p(500,20,0,80,10)]),J=Math.PI*20**4/32;near(s.rows[0].J,J);near(s.rows[0].theta,10000*500/(80000*J));near(s.reaction,-10)});
t('right torque cumulative signs',()=>{let s=m.solve([p(100,20,0,80,-7),p(100,20,0,80,10)]);near(s.rows[0].internal,3);near(s.rows[1].internal,10);near(s.reaction,-3)});
t('negative torque and cancellation',()=>{let s=m.solve([p(100,20,0,80,20),p(100,20,0,80,-10)]);near(s.rows[0].internal,10);near(s.rows[1].internal,-10);near(s.total,0);near(s.reaction,-10)});
t('hollow gives lower J and greater twist',()=>{let a=m.solve([p(500,30,10,70,12)]),b=m.solve([p(500,30,0,70,12)]);near(a.rows[0].J,Math.PI*(30**4-10**4)/32);near(a.total/b.total,b.rows[0].J/a.rows[0].J)});
t('equal identical series equals one segment',()=>{let a=m.solve([p(200,50,0,75,0),p(300,50,0,75,30)]),b=m.solve([p(500,50,0,75,30)]);near(a.total,b.total)});
t('reject invalid dimensions and blanks',()=>{for(let r of [p(0,20,0,80,2),p(1,20,20,80,2),p(1,20,-1,80,2),p(1,20,0,0,2),p(1,20,0,80,'')])a.throws(()=>m.solve([r]));});
t('decimal thickness boundary robust to binary rounding',()=>{let s=m.solve([p(100,2.3,2.2,80,1)]);a.ok(s.rows[0].J>0);a.throws(()=>m.solve([p(100,2.3,2.21,80,1)]));a.throws(()=>m.solve([p(100,2.3,2.20000000001,80,1)]));});

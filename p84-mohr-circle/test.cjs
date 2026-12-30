const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js'),p={sx:80,sy:20,tau:40};
const near=(x,y)=>a.ok(Math.abs(x-y)<1e-9*Math.max(1,Math.abs(y)),x+' != '+y);
t('classic 30-40-50 radius',()=>{let d=m.solve(p);near(d.C,50);near(d.R,50);near(d.s1,100);near(d.s2,0)});
t('rotation transform sign',()=>{let d=m.solve(p),v=d.at(45);near(v.sx,90);near(v.sy,10);near(v.tau,-30);near(d.at(90).sx,20);near(d.at(90).tau,-40)});
t('principal plane and max shear',()=>{let d=m.solve(p);near(d.at(d.thetaP).sx,d.s1);near(d.at(d.thetaP).tau,0);near(d.at(d.thetaS).tau,d.R)});
t('trace determinant and circle invariants',()=>{let d=m.solve({sx:-50,sy:30,tau:-19});for(let n=-180;n<=180;n+=3){let v=d.at(n);near(v.sx+v.sy,-20);near(v.sx*v.sy-v.tau*v.tau,-1500-361);near(Math.hypot(v.sx-d.C,v.tau),d.R)}});
t('equal biaxial has undefined principal orientation but 3D shear',()=>{let d=m.solve({sx:50,sy:50,tau:0});a.equal(d.thetaP,null);a.equal(d.thetaS,null);near(d.R,0);near(d.tau3D,25);near(d.at(23).sx,50)});
t('invalid input',()=>{for(const patch of [{sx:''},{tau:1001},{sy:NaN}])a.throws(()=>m.solve({...p,...patch}));a.throws(()=>m.solve(p).at(181))});

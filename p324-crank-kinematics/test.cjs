const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('外死点',()=>{let z=M.solve(.1,.4,0,3);a.equal(z.x,.5);a.equal(z.v,0);a.ok(Math.abs(z.acc+1.125)<1e-12)});
t('内死点',()=>{let z=M.solve(.1,.4,180,3);a.ok(Math.abs(z.x-.3)<1e-12);a.equal(z.v,0);a.ok(Math.abs(z.acc-.675)<1e-12)});
t('杆长约束',()=>{let z=M.solve(.3,.4,75,3);a.ok(Math.abs(Math.hypot(z.x-z.cx,z.cy)-.4)<1e-12)});
t('数值导数',()=>{let r=.1,l=.2,w=4,q=57,h=1e-3,deg=h*180/Math.PI,d=M.solve(r,l,q,w),p=M.solve(r,l,q+deg,w),m=M.solve(r,l,q-deg,w);a.ok(Math.abs((p.x-m.x)*w/(2*h)-d.v)<1e-6);a.ok(Math.abs((p.v-m.v)*w/(2*h)-d.acc)<1e-5)});
t('零速',()=>{let z=M.solve(.1,.2,45,0);a.equal(z.v,0);a.equal(z.acc,0)});
t('非法',()=>{a.throws(()=>M.solve(.1,.1,45,3));a.throws(()=>M.solve(.1,.4,361,3));a.throws(()=>M.solve(0,.3,45,3))});
t('十进制边界',()=>{a.doesNotThrow(()=>M.solve(.099,.1,90,10));a.throws(()=>M.solve(.09900000000000002,.1,90,10))});

const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js'),p={mode:'V',area:100,d1:1,d2:2,k1:2,k2:4,V:12,Q:1};
const near=(x,y,e=1e-10)=>a.ok(Math.abs(x-y)<e*Math.max(1,Math.abs(y)),x+' != '+y);
t('equal electrical thickness half voltage',()=>{let d=m.solve(p);near(d.rows[0].V,6);near(d.rows[1].V,6);near(d.C*1e12,88.541878128);near(d.rows[0].E,6000);near(d.rows[1].E,3000)});
t('constant D normal and energy sum',()=>{let d=m.solve(p);near(d.rows[0].D,d.rows[1].D);near(d.rows.reduce((s,x)=>s+x.U,0),.5*d.C*d.V*d.V);near(d.U,.5*d.Q*d.V)});
t('fixed charge agrees with fixed voltage roundtrip',()=>{let a0=m.solve(p),d=m.solve({...p,mode:'Q',Q:a0.Q*1e9});near(d.V,p.V);near(d.C,a0.C);near(d.U,a0.U)});
t('uniform dielectric equivalent to single gap',()=>{let d=m.solve({...p,k1:3,k2:3});near(d.C,m.eps0*3*.01/.003);near(d.rows[0].E,d.rows[1].E)});
t('negative V flips fields but energy positive, zero source',()=>{let d=m.solve({...p,V:-12});a.ok(d.rows[0].E<0);a.ok(d.U>0);d=m.solve({...p,V:0});near(d.U,0);near(d.Q,0)});
t('invalid thickness, area or permittivity',()=>{for(let x of [{d1:0},{area:''},{k2:0},{mode:'x'},{V:101}])a.throws(()=>m.solve({...p,...x}))});

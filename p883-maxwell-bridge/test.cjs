const assert=require('node:assert/strict');const M=require('./model.js');let n=0,max=0;
function near(a,b,t=1e-9){n++;max=Math.max(max,Math.abs(a-b));assert.ok(Math.abs(a-b)<=t*Math.max(1,Math.abs(b)),a+' != '+b)}
for(const Rx of [100,250,500,1000,1600])for(const L of [.02,.1,.3,.8])for(const f of [100,500,2000])for(const R2 of [500,1000,2000]){
 const R3=1000;const b=M.balance(Rx,L,R2,R3);near(b.R4*Rx,R2*R3);near(b.C4*R2*R3,L);
 let a=M.solve({Rx,L,f,R2,R3,R4:b.R4,C4:b.C4});near(a.mag,0,1e-10);near(a.inferredR,Rx);near(a.inferredL,L);
 for(const delta of [.5,1.3,2]){
 const p=M.solve({Rx,L,f,R2,R3,R4:b.R4*delta,C4:b.C4/1.3});
 const Zx=[Rx,2*Math.PI*f*L];const w=2*Math.PI*f;
 near(p.Va.re,R2*(Rx+R2)/((Rx+R2)**2+Zx[1]**2));near(p.Va.im,-R2*Zx[1]/((Rx+R2)**2+Zx[1]**2));
 // Vb = 1/(1+R3/R4+jωR3C4) using nodal admittance, independent from series divider Zp.
 const g=1+R3/(b.R4*delta),y=w*R3*b.C4/1.3;
 near(p.Vb.re,g/(g*g+y*y));near(p.Vb.im,-y/(g*g+y*y));near(p.mag,Math.hypot(p.Va.re-p.Vb.re,p.Va.im-p.Vb.im));
 }
}
assert.throws(()=>M.balance(0,.1,1000,1000));assert.throws(()=>M.solve({Rx:1,L:0,f:0,R2:1,R3:1,R4:1,C4:1}));n+=2;
console.log('PASS',n,'checks; max absolute numerical comparison error',max);

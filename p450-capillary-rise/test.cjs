const assert=require('node:assert/strict'),M=require('./model');let count=0;function c(a,b,eps=1e-10){assert.ok(Math.abs(a-b)<eps*Math.max(1,Math.abs(a),Math.abs(b)));count++}function ok(v){assert.ok(v);count++}
let a=M.solve(1,72,1000,0);c(a.h,0.144/(1000*9.81*.001));c(a.dp,-144);let b=M.solve(1,72,1000,180);c(b.h,-a.h);c(b.dp,-a.dp);let z=M.solve(1,72,1000,90);c(z.h,0);ok(z.state==='齐平');
for(let r of [.01,.1,1,10])for(let s of [1,72,100])for(let rho of [100,1000,2000])for(let t of [0,30,90,120,180]){z=M.solve(r,s,rho,t);c(z.dp,-z.rho*9.81*z.h);c(z.F,z.rho*9.81*Math.PI*z.r*z.r*z.h);c(z.Bo,r*r/(z.cap*1e3)**2);ok(z.small===(z.Bo<=.1));ok(t<90?z.h>0:t>90?z.h<0:z.h===0)}
for(let v of [[0,72,1000,0],[1,0,1000,0],[1,72,0,0],[1,72,1000,181]]){assert.throws(()=>M.solve(...v));count++}
console.log('PASS',count,'signed heights, pressure and force balance, Bond number, 180 cases, input bounds')

const assert=require('node:assert/strict'),M=require('./model');let count=0;function c(a,b,eps=1e-9){assert.ok(Math.abs(a-b)<eps*Math.max(1,Math.abs(a),Math.abs(b)),JSON.stringify({a,b}));count++}function ok(b){assert.ok(b);count++}
let s=M.solve(.1,2500,1000,.1,.1);ok(s.rows[0].valid);ok(!s.rows[1].valid);
let n=M.solve(5,2500,1000,.001,.1);ok(!n.rows[0].valid);ok(n.rows[1].valid);
for(let r of [.01,.1,1,10])for(let mu of [.0005,.1,10])for(let rho of [501,2500,10000]){const z=M.solve(r,rho,500,mu,.1),[a,b]=z.rows;
 c(a.v,(2/9)*(rho-500)*9.81*(r/1000)**2/mu);c(b.v,Math.sqrt(8*(rho-500)*9.81*(r/1000)/(3*500*.44)));
 c(z.b*a.v,z.F);c(z.k*b.v*b.v,z.F);c(a.v/a.tau,z.gEff);c(b.v/b.tau,z.gEff);
 c(M.fraction(0,a.t95,a.tau),.95);c(M.fraction(1,b.t95,b.tau),.95);ok(a.vAt>=0&&a.vAt<=a.v&&b.vAt>=0&&b.vAt<=b.v);
}
for(let v of [[0,2000,1000,.1,0],[1,1000,1000,.1,0],[1,2000,1000,0,0],[1,2000,1000,.1,-1]]){assert.throws(()=>M.solve(...v));count++}
console.log('PASS',count,'assertions; 36 parameter sets, closed form force balances, initial slopes, t95, range and Re');

const assert=require('node:assert/strict'),M=require('./model');let count=0;function c(a,b,e=1e-12){assert.ok(Math.abs(a-b)<e*Math.max(1,Math.abs(a),Math.abs(b)));count++}function ok(v){assert.ok(v);count++}
let a=M.norm(1);c(a.exact,1-1/Math.sqrt(2));c(a.point,.5);
let s=M.sweep();ok(s.length===28);for(let z of s){ok(z.exact>0&&z.exact<1&&z.ep>=0&&z.ec>=0);c(z.Ex/z.E0,z.exact);c(z.Epoint,z.Q/(4*Math.PI*M.EPS*(z.z/100)**2));if(z.q<.01)ok(z.ep<z.ec);if(z.q>100)ok(z.ec<z.ep)}
for(let i=-5;i<=4;i++){let q=10**i,z=M.norm(q);ok(z.exact>M.norm(q*1.1).exact)}
let b=M.solve(1,1,10),d=M.solve(10,10,20);c(d.Ex/b.Ex,2);c(d.ec,b.ec);
for(let v of [[0,1,10],[1,0,10],[1,1,0],[1,1001,10]]){assert.throws(()=>M.solve(...v));count++}
console.log('PASS',count,'assertions: finite-disk normalized limits, charge consistency, monotonicity, scaling, input guard')

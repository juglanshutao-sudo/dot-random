const assert=require('node:assert/strict'),M=require('./model');let count=0;function c(a,b,e=1e-10){assert.ok(Math.abs(a-b)<e*Math.max(1,Math.abs(a),Math.abs(b)));count++}function ok(v){assert.ok(v);count++}
for(let R of [1,10,50,1000])for(let q of [.001,.01,.1,.2,.5,.9,1]){let z=M.solve(R,q);c(z.exact,Math.PI/2*(R**4-z.ri**4));c(z.A,Math.PI*(R*R-z.ri*z.ri));c(z.thin+z.correction,z.exact);c(z.k*z.k*z.A,z.exact);ok(z.err<0&&z.wrong>0);
 // Composite Simpson on radial ring integral independent of formula
 let N=32,h=z.t/N,sum=0;for(let i=0;i<=N;i++)sum+=(i===0||i===N?1:i%2?4:2)*(z.ri+i*h)**3;
 c(2*Math.PI*h*sum/3,z.exact);
}
let a=M.solve(1,1);c(a.exact,Math.PI/2);c(a.err,-.5);c(a.wrong,3);let b=M.solve(10,.1),d=M.solve(100,.1);c(d.exact/b.exact,1e4);c(d.err,b.err);for(let v of [[0,.1],[1001,.1],[1,0],[1,1.1]]){assert.throws(()=>M.solve(...v));count++}console.log('PASS',count,'assertions: radial Simpson independent integral, exact correction, scaling, solid/thin signs, input bounds')

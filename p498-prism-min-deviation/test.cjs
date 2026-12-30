const assert=require('node:assert/strict'),M=require('./model');let count=0;function c(a,b,e=1e-9){assert.ok(Math.abs(a-b)<e);count++}function ok(v){assert.ok(v);count++}
let a=M.solve(1.5,1,60,50);c(a.min,2*Math.asin(.75)*180/Math.PI-60);
for(let n1 of [1.1,1.5,2,3])for(let n0 of [1,1.33,1.9])if(n1>n0)for(let A of [10,30,60,80]){
 let z=M.solve(n1,n0,A,0);if(z.star!==null&&z.star<=89.9){let p=M.solve(n1,n0,A,z.star);c(p.delta,z.min);c(p.r1,A/2);c(p.r2,A/2);c(p.exit,p.i);}
 for(let i of [0,10,30,45,60,80,89.9]){let w=M.solve(n1,n0,A,i);c(w.r1+w.r2,A);c(n0*Math.sin(i*Math.PI/180),n1*Math.sin(w.r1*Math.PI/180));if(w.delta!==null){ok(w.min===null||w.delta>=w.min-1e-9);c(n1*Math.sin(w.r2*Math.PI/180),n0*Math.sin(w.exit*Math.PI/180));if(w.exit>=0&&w.exit<=89.9){let rev=M.solve(n1,n0,A,w.exit);c(rev.delta,w.delta,1e-8)}}else ok(w.kind!=='正常两面折射')}
}
for(let v of [[1,1,60,50],[1.5,1,9,50],[1.5,1,60,90],[4,1,60,50]]){assert.throws(()=>M.solve(...v));count++}console.log('PASS',count,'assertions: Snell at both faces, symmetry/reversibility, min, TIR and boundaries')

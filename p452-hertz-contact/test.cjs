const assert=require('node:assert/strict'),M=require('./model');let count=0;function c(a,b,e=1e-9){assert.ok(Math.abs(a-b)<e*Math.max(1,Math.abs(a),Math.abs(b)));count++}function ok(v){assert.ok(v);count++}
let z=M.solve(10,0,70,.3,200,.3);ok(!z.contact);c(z.a,0);c(z.p0,0);c(z.k,0);
for(let R of [1,10,100])for(let F of [.01,1,100,1000])for(let E of [1,70,400])for(let v of [0,.3,.49]){z=M.solve(R,F,E,v,200,.3);c(z.back,F);c(z.p0/z.mean,1.5);c(z.a*z.a/z.R,z.delta);ok(Math.abs(z.forceIntegral-z.F)/F<1e-7);c(M.p(z,0),z.p0);c(M.p(z,1),0);c(M.p(z,.6)/z.p0,.8);c(z.k,2*z.E*z.a);ok(z.small===(z.ratio<=.05));}
let a=M.solve(10,1,70,.3,200,.3),b=M.solve(10,8,70,.3,200,.3);c(b.a/a.a,2);c(b.delta/a.delta,4);c(b.p0/a.p0,2);
for(let v of [[0,1,70,.3,200,.3],[1,-1,70,.3,200,.3],[1,1,0,.3,200,.3],[1,1,70,.5,200,.3]]){assert.throws(()=>M.solve(...v));count++}assert.throws(()=>M.p(a,1.01));count++;
console.log('PASS',count,'assertions: 108 load, radius, elastic properties; pressure integral, inverse load, scaling, zero, bounds')

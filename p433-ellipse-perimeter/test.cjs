
const assert=require('node:assert/strict'), M=require('./model.js');let count=0;function ok(c){assert.ok(c);count++}
let z=M.calc(4,1,16);ok(Math.abs(z.reference-8*Math.PI)<1e-11);ok(z.rows.slice(0,3).every(x=>Math.abs(x.rel)<1e-13));ok(z.rows[3].p<z.reference);
z=M.calc(4,.001,8);ok(z.reference>16&&z.reference<16.001);ok(z.rows[0].rel<0&&z.rows[1].rel<0);ok(Math.abs(z.rows[1].rel)<Math.abs(z.rows[0].rel));ok(z.history.at(-1).delta<1e-11);
let d=M.calc(10,.2,64),e=M.calc(.01,.2,64);ok(Math.abs(d.reference/e.reference-1000)<1e-10);ok(d.rows.every((x,i)=>x.rel===e.rows[i].rel));
ok(M.chord(.2,64)>M.chord(.2,8));ok(M.chord(.2,64)<M.oracle(.2).value);
for(let args of [[0,1,16],[1,0,16],[1,1.01,16],[1,.5,9],[1,.5,4098],[NaN,1,16]]){assert.throws(()=>M.calc(...args));count++}
let s=M.sweep();ok(s.length===41);ok(s.every(d=>d.lastDelta<1e-11));ok(s[0].q===.001&&s.at(-1).q===1);
console.log('PASS',count,'assertions; circle, near-degenerate, scaling, polygon lower bound, invalid and sweep');

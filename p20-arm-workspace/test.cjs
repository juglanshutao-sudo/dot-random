const test=require('node:test'),A=require('node:assert/strict'),M=require('./model.js');const c=(a,b,t=1e-7)=>A(Math.abs(a-b)<t,a+' != '+b);
test('two inverse branches both match target',()=>{let r=M.ik(120,80,100,60);A.equal(r.kind,'two');A.equal(r.solutions.length,2);for(let s of r.solutions){c(s.tip[0],100);c(s.tip[1],60);A(s.det*s.branch>0)}});
test('outer and inner boundary singular; outside unreachable',()=>{A.equal(M.ik(120,80,200,0).kind,'singular');A.equal(M.ik(120,80,40,0).kind,'singular');A.equal(M.ik(120,80,201,0).kind,'unreachable');A.equal(M.ik(120,80,39,0).kind,'unreachable')});
test('equal lengths origin infinitely many folded positions; unequal origin unreachable',()=>{A.equal(M.ik(100,100,0,0).kind,'infinite');A.equal(M.ik(100,80,0,0).kind,'unreachable')});
test('forward then inverse for angles ordinary cases',()=>{for(let a of [-135,-45,0,45,130])for(let b of [-120,-40,25,100]){let p=M.fk(90,130,a,b),r=M.ik(90,130,...p.tip);A.equal(r.solutions.length,2);for(let s of r.solutions)A(s.residual<1e-7)}});
test('equal arm near folded origin not falsely infinite',()=>{let r=M.ik(100,100,.0001,.0001);A.equal(r.kind,'near-singular');A.equal(r.solutions.length,2);A(r.solutions.every(s=>s.residual<1e-6))});
test('bad lengths/target/angles rejected',()=>{A.throws(()=>M.ik(1e-300,100,0,0));A.throws(()=>M.ik(100,100,Infinity,0));A.throws(()=>M.fk(100,100,0,3600))});

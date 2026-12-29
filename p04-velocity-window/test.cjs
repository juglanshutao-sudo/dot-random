const test=require('node:test'),assert=require('node:assert/strict'),M=require('./model.js');
test('quadratic derivatives exact including edges and irregular timestamps',()=>{let t=[0,.1,.35,.41,.7,.95,1.2,1.6,2];let rows=M.estimate(t.map(x=>[x,2+3*x+4*x*x]),7,2);for(let p of rows){assert(Math.abs(p.fit-(3+8*p.t))<1e-8);assert(Math.abs(p.central-(3+8*p.t))<1e-8)}});
test('central difference and 5-point formula agree with known weights',()=>{let t=Array.from({length:9},(_,i)=>i);let a=M.weights(t,4,3,2).coeff,b=M.weights(t,4,5,2).coeff;assert.deepEqual(a,[-.5,0,.5]);b.forEach((v,i)=>assert(Math.abs(v-[-.2,-.1,0,.1,.2][i])<1e-12))});
test('same seed deterministic, different seed differs',()=>{assert.deepEqual(M.demo(1,.1,13),M.demo(1,.1,13));assert.notDeepEqual(M.demo(1,.1,13),M.demo(1,.1,14))});
test('slower noisy signal improves but fast noiseless can worsen',()=>{let a=M.demo(1,.15,7),m=M.metrics(M.estimate(a.data,11,2),a.truth,11);assert(m.fit<m.central);let b=M.demo(8,0,7),n=M.metrics(M.estimate(b.data,31,2),b.truth,31);assert(n.fit>n.central)});
test('invalid duplicate t and nonfinite CSV rejected',()=>{assert.throws(()=>M.parse('time_s,position_mm\n0,1\n1,2\n1,3\n2,3\n3,5'));assert.throws(()=>M.parse('time_s,position_mm\n0,1\n1,2\n2,3\n3,\n4,5'))});

test('extreme finite times and positions reject unstable derived results',()=>{assert.throws(()=>M.estimate(Array.from({length:5},(_,i)=>[i*1e-320,i]),5,2));assert.throws(()=>M.estimate(Array.from({length:5},(_,i)=>[i,i%2?1e308:-1e308]),5,2));assert.throws(()=>M.demo(1,.1,-1))});

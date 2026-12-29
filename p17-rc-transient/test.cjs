const test=require('node:test'),A=require('node:assert/strict'),M=require('./model.js');let c=(a,b,t=1e-10)=>A(Math.abs(a-b)<t*Math.max(1,Math.abs(b)),a+' != '+b);
test('known 1 tau arbitrary initial',()=>{let m=M.create(1000,1000,2,[{ms:1000,v:12}]);c(m.tau,1);c(m.final,12-10/Math.E);c(M.evaluate(m,0).i,.01)});
test('discharge signed current and source energy',()=>{let m=M.create(1000,1000,10,[{ms:1000,v:0}]);c(m.final,10/Math.E);A(M.evaluate(m,0).i<0);c(m.energySource,0);c(m.heat,-m.delta)});
test('capacitor voltage continuous at step but source/current discontinuous',()=>{let m=M.create(1000,1000,2,[{ms:1000,v:12},{ms:1000,v:-3}]);let a=M.evaluate(m,1,'left'),b=M.evaluate(m,1);c(a.vc,b.vc);A(a.i>0&&b.i<0);c(a.vs,12);c(b.vs,-3);for(let p of M.sample(m))c(p.vs,p.vr+p.vc)});
test('energy conserved across positive negative steps',()=>{for(let v of [-100,0,100]){let m=M.create(47,220,v,[{ms:.1,v:40},{ms:200,v:-16},{ms:5000,v:9}]);c(m.residual,0);A(m.heat>=0)}});
test('zero change and tiny dt stable',()=>{let m=M.create(1e9,1e6,4,[{ms:.001,v:4}]);c(m.delta,0);c(m.heat,0);A(M.create(1e9,1e6,4,[{ms:.001,v:8}]).segments[0].heat>0)});
test('reject out of range and blank fields',()=>{A.throws(()=>M.create(1e-300,1,0,[{ms:1,v:0}]));A.throws(()=>M.parse('duration_ms,voltage_v\n1,'));A.throws(()=>M.parse('duration_ms,voltage_v\n1e309,2'));A.throws(()=>M.parse('duration_ms,voltage_v\n1,101'))});

test('adaptive sampling captures time constant for long segments',()=>{let m=M.create(1,1,0,[{ms:100000,v:5}]),a=M.sample(m);A(a.some(p=>p.t===m.tau));A(a.some(p=>p.t<m.tau));c(a.at(-1).vc,5)});

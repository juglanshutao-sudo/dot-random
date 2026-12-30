const test=require('node:test'),assert=require('node:assert/strict'),m=require('./model.js');
test('causal filter impulse',()=>{const a=m.filter([0,0,3,0,0,0],3);assert.deepEqual(a.sma,[0,0,1,1,1,0]);assert.equal(a.ema[2],1.5);assert.equal(a.ema[3],.75)});
test('N=1 identity',()=>{const a=m.filter([3,-2,1],1);assert.deepEqual(a.sma,[3,-2,1]);assert.deepEqual(a.ema,[3,-2,1])});
test('step delays measured on zero noise',()=>{const a=m.run({seed:0,N:9,sigma:0,freq:2});assert.equal(a.step.sma.t50,4);assert.equal(a.step.sma.t90,8);assert.equal(a.step.ema.t50,3);assert.equal(a.step.ema.t90,10)});
test('constant/seed deterministic',()=>{const p={seed:17,N:21,sigma:2,freq:1};assert.deepEqual(m.run(p),m.run(p));assert.notDeepEqual(m.run(p),m.run({...p,seed:18}));assert.equal(m.run({...p,sigma:0}).noise.sma,0)});
test('fundamental preserved with N=1',()=>{const a=m.run({N:1,seed:2,sigma:0,freq:5});assert.ok(Math.abs(a.sine.sma.gain-1)<1e-12);assert.ok(Math.abs(a.sine.ema.phase)<1e-12)});
test('invalid input rejected',()=>{for(const patch of [{seed:''},{N:0},{N:2.1},{freq:50},{sigma:-1}])assert.throws(()=>m.run({...{seed:2,N:5,sigma:.5,freq:2},...patch}))});
test('notch zero gain has undefined phase',()=>{const a=m.run({N:100,seed:2,sigma:0,freq:1});assert.ok(a.sine.sma.gain<1e-8);assert.equal(a.sine.sma.phase,null)});

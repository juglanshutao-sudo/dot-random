const assert=require('node:assert/strict'),{solve}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function near(a,b){assert(Math.abs(a-b)<1e-9)}
t('ratio',()=>near(solve(10,20,.3,180).ratio,Math.exp(.3*Math.PI)));
t('direction',()=>{assert.equal(solve(10,20,.3,180).tight,'B');assert.equal(solve(20,10,.3,180).tight,'A')});
t('zero',()=>{assert(solve(10,10,0,360).feasible);assert(!solve(10,11,0,360).feasible)});
t('no contact',()=>{assert(!solve(1,2,1,0).feasible)});
t('threshold',()=>assert(solve(10,10*Math.exp(.5),.5,180/Math.PI).feasible));
t('bounds',()=>{assert.throws(()=>solve(0,10,.1,20));assert.throws(()=>solve(1,10,-1,20));assert.throws(()=>solve(1,10,1,361))});console.log(n+' passed')

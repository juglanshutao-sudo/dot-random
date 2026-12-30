const assert=require('node:assert/strict'),{solve,SIGMA}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function close(a,b){assert(Math.abs(a-b)<1e-9*Math.max(1,Math.abs(a),Math.abs(b)))}
t('zero',()=>{let a=solve(300,.5,0);assert.equal(a.T,300);assert.equal(a.delta,0);assert.equal(a.error,0)});
t('exact',()=>{let a=solve(300,.8,1000);close(SIGMA*.8*(a.T**4-300**4),1000);assert(a.linear>a.T)});
t('cooling',()=>{let a=solve(300,1,-200);assert(a.delta<0&&a.linear>a.T)});
t('tiny increment',()=>{let a=solve(300,1,1e-12);assert(a.delta>0);assert(a.error>0);close(a.delta,a.linearDelta)});
t('absolute boundary',()=>{let q=-SIGMA*.8*300**4,a=solve(300,.8,q);assert.equal(a.status,'zeroK');assert.equal(a.T,0);assert.equal(solve(300,.8,q-1e-5).status,'impossible')});
t('bounds',()=>{assert.throws(()=>solve(0,.5,100));assert.throws(()=>solve(300,0,100));assert.throws(()=>solve(300,1,Infinity))});console.log(n+' passed')

const assert=require('node:assert/strict'),{solve}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function close(a,b){assert(Math.abs(a-b)<1e-9*Math.max(1,Math.abs(a),Math.abs(b)))}
t('DC loaded',()=>{let a=solve(10,10,10,0);assert.equal(a.mag,0);assert.equal(a.phase,null)});
t('corner',()=>{let a=solve(10,10,10,1/(2*Math.PI*1e4*2e-8));close(a.mag,.5/Math.sqrt(2));close(a.phase,45)});
t('high',()=>{let a=solve(10,30,100,1e7);close(a.mag,.25)});
t('KCL complex',()=>{let a=solve(30,11,5,2000);close(a.kclRe,0);close(a.kclIm,0)});
t('amplitude',()=>{let a=solve(10,10,10,100);assert(a.mag>0&&a.mag<.5)});
t('invalid',()=>{assert.throws(()=>solve(0,10,10,1));assert.throws(()=>solve(10,10,0,1));assert.throws(()=>solve(1,1,1,-1))});t('positive subnormal frequency',()=>{let a=solve(.01,.01,.01,Number.MIN_VALUE);assert.equal(a.x,0);assert.equal(a.mag,0);assert.equal(a.phase,90);assert(a.underflow);assert(!solve(.01,.01,.01,0).underflow)});console.log(n+' passed')

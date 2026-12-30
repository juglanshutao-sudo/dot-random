const assert=require('node:assert/strict'),{solve}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function close(a,b){assert(Math.abs(a-b)<1e-9*Math.max(1,Math.abs(a),Math.abs(b)))}
t('series',()=>{let a=solve(10,20,5,1,1);close(a.aiding,40);close(a.opposing,20)});
t('perfect equal',()=>{let a=solve(10,10,10,1,-1);close(a.opposing,0);close(a.energy,0);assert(a.semidefinite)});
t('energy',()=>{let a=solve(10,20,5,2,-3);close(a.energy,.5*(10*4+20*9-60)*.001)});
t('zero M',()=>{let a=solve(10,20,0,1,2);close(a.aiding,a.opposing);close(a.k,0)});
t('coupling reject',()=>{assert.throws(()=>solve(10,10,10.1,1,1));assert.throws(()=>solve(10,10,-1,1,1))});
t('bounds',()=>{assert.throws(()=>solve(0,10,0,1,1));assert.throws(()=>solve(10,10,1,Infinity,1))});console.log(n+' passed')

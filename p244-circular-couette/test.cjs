const assert=require('node:assert/strict'),{solve}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function close(a,b){assert(Math.abs(a-b)<1e-9*Math.max(1,Math.abs(a),Math.abs(b)))}
t('no slip',()=>{let a=solve(20,40,.1,1,100,0);close(a.sample(a.ri).omega,a.wi);close(a.sample(a.ro).omega,a.wo)});
t('solid rotation',()=>{let a=solve(20,40,.1,1,100,100);close(a.B,0);close(a.ti,0);close(a.sample(.03).omega,a.wi)});
t('torque',()=>{let a=solve(20,40,.1,1,100,0);close(a.ti,2*Math.PI*a.ri*a.ri*a.L*a.sample(a.ri).tau);close(a.to,-a.ti);assert(a.diss>=0)});
t('counter rotation',()=>{let a=solve(20,40,.1,1,-100,100);assert(a.ti>0&&a.to<0);assert(a.diss>0)});
t('thin gap',()=>{let a=solve(20,20.1,.1,1,100,0);assert(Number.isFinite(a.ti));close(a.sample(a.ro).v,0)});
t('bounds',()=>{assert.throws(()=>solve(40,20,.1,1,100,0));assert.throws(()=>solve(20,20,.1,1,100,0));assert.throws(()=>solve(20,40,.1,0,100,0))});console.log(n+' passed')

const assert=require('node:assert/strict'),{solve}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function close(a,b){assert(Math.abs(a-b)<1e-9*Math.max(1,Math.abs(a),Math.abs(b)))}
t('temperature base',()=>{let a=solve(20,2,100,200,20,80,20);close(a.sample(0).T,80);close(a.sample(1).Q,0);assert(a.tip>20&&a.tip<80)});
t('zero convection',()=>{let a=solve(20,2,100,200,0,80,20);assert.equal(a.Q,0);assert.equal(a.tip,80);assert.equal(a.eta,1)});
t('equal temps',()=>{let a=solve(20,2,100,200,20,20,20);assert.equal(a.Q,0);assert.equal(a.tip,20);assert(a.eta<1)});
t('heat rate',()=>{let a=solve(20,2,100,200,20,80,20);close(a.Q,a.eta*a.h*a.P*a.L*(80-20))});
t('large mL',()=>{let a=solve(.01,.01,10000,.01,10000,500,20);assert(Number.isFinite(a.tip));assert(Number.isFinite(a.Q));assert(a.eta>0&&a.eta<1)});
t('invalid',()=>{assert.throws(()=>solve(0,2,100,200,20,80,20));assert.throws(()=>solve(20,2,100,0,20,80,20));assert.throws(()=>solve(20,2,100,200,-1,80,20))});console.log(n+' passed')

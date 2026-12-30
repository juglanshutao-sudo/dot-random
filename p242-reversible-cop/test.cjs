const assert=require('node:assert/strict'),{solve}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function close(a,b){assert(Math.abs(a-b)<1e-9*Math.max(1,Math.abs(a),Math.abs(b)))}
t('COP',()=>{let a=solve(270,300,1);close(a.copR,9);close(a.copHP,10)});
t('energy',()=>{let a=solve(220,400,12);close(a.Qh,a.Qc+a.W);close(a.Qc/220,a.Qh/400)});
t('difference',()=>{let a=solve(300,301,.1);close(a.copHP-a.copR,1)});
t('zero work',()=>{let a=solve(270,300,0);assert.equal(a.Qh,0);assert.equal(a.Qc,0);close(a.copR,9)});
t('near equal',()=>{let a=solve(300,300.00001,1);assert(a.copR>1e7);assert(Number.isFinite(a.Qh))});
t('invalid',()=>{assert.throws(()=>solve(0,300,1));assert.throws(()=>solve(300,300,1));assert.throws(()=>solve(300,299,1));assert.throws(()=>solve(270,300,-1))});t('exact decimal minimum gap',()=>{for(let [Tc,Th] of [[300,300.000001],[1,1.000001],[1999.999999,2000]]){let a=solve(Tc,Th,1);assert.equal(a.dt,1e-6);close(a.copR,Tc/1e-6)}assert.throws(()=>solve(300,300.0000009999999,1));assert.throws(()=>solve(1,1.000000999999,1))});console.log(n+' passed')

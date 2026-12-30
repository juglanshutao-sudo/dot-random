const assert=require('node:assert/strict'),{solve}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function close(a,b){assert(Math.abs(a-b)<1e-9*Math.max(1,Math.abs(a),Math.abs(b)))}
t('uncompensated',()=>{let a=solve(100,50,300,400,0);close(a.beforeS,500);close(a.afterS,500);close(a.afterPF,.6)});
t('exact balance',()=>{let a=solve(100,50,300,400,0),b=solve(100,50,300,400,a.balanceC);close(b.afterPF,1);assert.equal(b.mode,'balanced');close(b.afterS,300)});
t('overcompensation',()=>{let a=solve(100,50,300,400,200);assert(a.Qnet<0);assert.equal(a.mode,'leading')});
t('current vector',()=>{let a=solve(120,60,500,1000,25);close(a.afterI,Math.hypot(a.realI,a.imagI))});
t('active invariant',()=>{let a=solve(100,50,300,0,10);assert.equal(a.P,300);assert(a.afterS>a.beforeS)});
t('invalid',()=>{assert.throws(()=>solve(0,50,300,400,0));assert.throws(()=>solve(100,0,300,400,0));assert.throws(()=>solve(100,50,0,400,0))});console.log(n+' passed')

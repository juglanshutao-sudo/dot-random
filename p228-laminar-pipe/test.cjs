const assert=require('node:assert/strict'),{solve}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function close(a,b){assert(Math.abs(a-b)<1e-9*Math.max(1,Math.abs(a),Math.abs(b)))}
t('Poiseuille',()=>{let a=solve('pressure',10,1,1,1000,100);close(a.Q,Math.PI*.01**4*100/(128*.001));close(a.uMax,2*a.u)});
t('diameter fourth',()=>{let a=solve('pressure',10,1,1,1000,100),b=solve('pressure',20,1,1,1000,100);close(b.Q/a.Q,16)});
t('inverse and sign',()=>{let a=solve('pressure',10,1,1,1000,-100),b=solve('flow',10,1,1,1000,a.Q*60000);close(b.dp,-100);assert(b.u<0)});
t('Re',()=>{let a=solve('pressure',100,1,1,1000,100000);assert(a.re>2300);assert(!a.laminarCandidate)});
t('zero',()=>{let a=solve('flow',10,1,1,1000,0);close(a.dp,0);close(a.re,0);assert.equal(a.darcy,null)});
t('bad input',()=>{assert.throws(()=>solve('flow',0,1,1,1000,1));assert.throws(()=>solve('x',10,1,1,1000,1));assert.throws(()=>solve('flow',10,1,1,1000,NaN))});console.log(n+' passed')

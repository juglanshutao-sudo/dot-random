const assert=require('node:assert/strict'),{solve,ratio}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function close(a,b){assert(Math.abs(a-b)<1e-9*Math.max(1,Math.abs(a),Math.abs(b)))}
t('sync speed',()=>{let a=solve(50,4,.04,.2);close(a.ns,1500);close(a.nr,1440);close(a.fr,2)});
t('peak',()=>close(solve(60,4,.2,.2).torque,1));
t('synchronous',()=>{let a=solve(50,4,0,.2);close(a.torque,0);close(a.nr,a.ns)});
t('generator sign',()=>{let a=solve(50,4,-.2,.2);close(a.torque,-1);assert(a.nr>a.ns)});
t('start',()=>{let a=solve(50,4,1,.2);close(a.nr,0);close(a.torque,2*5/(1+25))});
t('bounds',()=>{assert.throws(()=>solve(0,4,.1,.2));assert.throws(()=>solve(50,3,.1,.2));assert.throws(()=>solve(50,4,.1,0))});console.log(n+' passed')

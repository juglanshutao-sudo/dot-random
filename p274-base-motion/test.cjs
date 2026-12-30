const assert=require('node:assert/strict'),{solve}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function close(a,b){assert(Math.abs(a-b)<1e-9*Math.max(1,Math.abs(a),Math.abs(b)))}
t('DC transfer',()=>{let r=solve(0,.2);close(r.mag,1);close(r.phase,0);close(r.rel,0)});
t('undamped resonance',()=>{let r=solve(1,0);assert.equal(r.status,'unbounded');assert.equal(r.mag,null);assert.equal(r.phase,null)});
t('damped resonance',()=>{let r=solve(1,.25);close(r.mag,Math.sqrt(5));close(r.phase,Math.atan(.5)*180/Math.PI-90)});
t('cross at sqrt2',()=>{for(let z of [0,.1,1,2])close(solve(Math.SQRT2,z).mag,1)});
t('undamped above',()=>{let r=solve(2,0);close(r.mag,1/3);close(r.phase,-180);close(r.rel,4/3)});
t('bounds',()=>{assert.throws(()=>solve(-1,0));assert.throws(()=>solve(1,-1));assert.throws(()=>solve(1,1e-9))});console.log(n+' passed')

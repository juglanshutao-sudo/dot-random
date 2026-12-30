const assert=require('node:assert/strict'),{at,solve}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function close(a,b){assert(Math.abs(a-b)<1e-10)}
t('DC',()=>{let a=at(0);close(a.mag,1);close(a.phase,0)});
t('notch',()=>{let a=at(1);assert.equal(a.mag,0);assert.equal(a.phase,null)});
t('mirror',()=>{let a=at(.1),b=at(10);close(a.mag,b.mag);close(a.phase,-b.phase)});
t('complex exact',()=>{let a=at(.5);close(a.re,.75*.75/(.75**2+2**2));close(a.im,-.75*2/(.75**2+2**2))});
t('high frequency',()=>assert(at(1e9).mag>.999999));
t('inputs',()=>{assert.throws(()=>solve(0,1,1));assert.throws(()=>solve(1,1,-1));assert.throws(()=>at(Infinity));let a=solve(10,100,1);close(a.f0,1/(2*Math.PI*10000*1e-7));assert.equal(a.mag,0)});console.log(n+' passed')

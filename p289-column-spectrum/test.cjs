const assert=require('node:assert/strict'),{run}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}
t('spectrum',()=>{let a=run(16,'uniform');assert.equal(a.status,'converged');assert(Math.abs(a.lambda-a.discrete)<1e-10);assert(a.residual<1e-9)});
t('boundaries',()=>{let a=run(8,'ramp');assert.equal(a.shape[0],0);assert.equal(a.shape.at(-1),0)});
t('second order',()=>{let a=run(32,'uniform'),b=run(64,'uniform');assert(Math.abs(Math.log2(a.error/b.error)-2)<.01)});
t('grid spectrum',()=>{for(let n of [4,8,128,256]){let a=run(n,'ramp');assert(Math.abs(a.lambda-a.discrete)<1e-8)}});
t('cap',()=>assert.equal(run(64,'ramp',1).status,'cap'));
t('invalid',()=>{assert.throws(()=>run(3,'uniform'));assert.throws(()=>run(100,'bad'));assert.throws(()=>run(16,'uniform',0))});console.log(n+' passed')

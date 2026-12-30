const assert=require('node:assert/strict'),{solve}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function close(a,b){assert(Math.abs(a-b)<1e-8*Math.max(1,Math.abs(a),Math.abs(b)))}
t('plane stress',()=>{let a=solve(200,.3,[1000,0,0]).stress;close(a.sigma[0],200/.91);close(a.sigma[2],0);close(a.ez,-300/.7)});
t('plane strain',()=>{let a=solve(200,.3,[1000,0,0]).strain;close(a.sigma[0],200*.7/(1.3*.4));close(a.sigma[2],200*.3/(1.3*.4));close(a.ez,0)});
t('pure shear both',()=>{let x=solve(100,.25,[0,0,1000]);close(x.stress.sigma[3],40);close(x.strain.sigma[3],40)});
t('zero poisson',()=>{let x=solve(100,0,[10,20,30]);x.stress.sigma.forEach((v,i)=>close(v,x.strain.sigma[i]))});
t('energy nonnegative',()=>{for(let n of [-.9,0,.49]){let x=solve(200,n,[1000,-800,300]);assert(x.stress.energy>=0&&x.strain.energy>=0)}});
t('invalid',()=>{assert.throws(()=>solve(0,.3,[1,2,3]));assert.throws(()=>solve(100,.5,[1,2,3]));assert.throws(()=>solve(100,.3,[1,2,NaN]))});console.log(n+' passed')

const assert=require('node:assert/strict'),{solve}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function close(a,b){assert(Math.abs(a-b)<1e-9)}
t('sum',()=>close(solve([1,2,3],[10,10,10],10).out,-6));
t('weighted',()=>close(solve([1,2,3],[10,20,30],10).out,-3));
t('cancel',()=>close(solve([1,-2,0],[10,20,30],10).out,0));
t('KCL',()=>{let a=solve([3,-7,12],[.1,100,1000],9);close(a.currents.reduce((x,y)=>x+y,0)+a.feedback,0)});
t('zero',()=>close(solve([0,0,0],[1,2,3],4).out,0));
t('boundary',()=>{assert.throws(()=>solve([1,2,3],[0,1,1],1));assert.throws(()=>solve([NaN,2,3],[1,1,1],1));assert.throws(()=>solve([1,2,3],[1,1,1],0))});console.log(n+' passed')

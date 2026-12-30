const assert=require('node:assert/strict'),{make,run}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}
t('exact nodes',()=>{for(let mode of ['uniform','cheb']){let a=make('runge',12,mode);a.x.forEach((x,i)=>assert.equal(a.at(x),a.y[i]))}});
t('endpoints',()=>{for(let mode of ['uniform','cheb']){let a=make('exp',24,mode);assert.equal(a.at(-1),Math.exp(-1));assert.equal(a.at(1),Math.E)}});
t('Runge example',()=>{let a=run('runge',20);assert(a.uniform.max>10);assert(a.cheb.max<.03)});
t('exp example',()=>{let a=run('exp',12);assert(a.uniform.max<1e-10);assert(a.cheb.max<1e-10)});
t('metrics',()=>{for(let n of [4,8,16,24])for(let f of ['runge','exp']){let a=run(f,n);for(let m of ['uniform','cheb'])assert(a[m].max>=a[m].rms)}});
t('bounds',()=>{assert.throws(()=>make('exp',0,'cheb'));assert.throws(()=>make('bad',3,'cheb'));assert.throws(()=>make('exp',3,'bad'));assert.throws(()=>make('exp',3,'cheb').at(NaN))});console.log(n+' passed')

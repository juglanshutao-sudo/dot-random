const assert=require('node:assert/strict'),{run,exact}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}
t('exact',()=>{assert.equal(exact(0,1,10),0);assert.equal(exact(1,1,10),1);assert(Math.abs(exact(.2,1,0)-.2)<1e-15)});
t('equilibria',()=>{for(let m of ['euler','heun','rk4'])for(let y of [0,1])assert.equal(run(y,4,8,8,m).max,0)});
t('methods convergence',()=>{for(let [m,p] of [['euler',1],['heun',2],['rk4',4]]){let a=run(.1,1,4,80,m),b=run(.1,1,4,160,m);assert(Math.abs(Math.log2(a.max/b.max)-p)<.15)}});
t('overshoot',()=>{let a=run(.8,4,8,8,'euler');assert(a.outside>0);assert.notEqual(a.status,'complete')});
t('zero growth',()=>assert.equal(run(.3,0,4,16,'rk4').max,0));
t('bad params',()=>{assert.throws(()=>run(-1,1,4,8,'euler'));assert.throws(()=>run(.5,1,4,0,'heun'));assert.throws(()=>run(.5,1,4,8,'bad'))});console.log(n+' passed')

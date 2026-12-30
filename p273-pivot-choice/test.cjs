const assert=require('node:assert/strict'),{run,make}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}
t('zero pivot',()=>{let a=run(4,'tiny',0,123,'none'),b=run(4,'tiny',0,123,'partial');assert.equal(a.status,'zero-pivot');assert.equal(b.status,'success');assert(b.error<1e-12)});
t('tiny pivot',()=>{let a=run(4,'tiny',1e-16,123,'none'),b=run(4,'tiny',1e-16,123,'partial');assert(b.error<a.error);assert(b.swaps>0)});
t('random manufactured',()=>{let a=run(8,'random',0,123,'partial');assert.equal(a.status,'success');assert(a.error<1e-10)});
t('known truth',()=>{let a=make(5,'hilbert',0,0);for(let i=0;i<5;i++)assert.equal(a.b[i],a.A[i].reduce((s,x,j)=>s+x*a.truth[j],0))});
t('Hilbert error',()=>{let a=run(10,'hilbert',0,123,'partial');assert(a.error>a.residual)});
t('invalid',()=>{assert.throws(()=>run(0,'tiny',0,1,'partial'));assert.throws(()=>run(4,'bad',0,1,'partial'));assert.throws(()=>run(4,'tiny',-1,1,'partial'))});console.log(n+' passed')

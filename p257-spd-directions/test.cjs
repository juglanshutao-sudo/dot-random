const assert=require('node:assert/strict'),{run,make}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}
t('manufactured eigensystem',()=>{let a=make(8,100,'linear');for(let j=0;j<8;j++)for(let i=0;i<8;i++)assert(Math.abs(a.A[i].reduce((s,x,k)=>s+x*a.Q[k][j],0)-a.lambda[j]*a.Q[i][j])<1e-11)});
t('CG converges',()=>{let a=run(8,100,'linear','zero','cg');assert.equal(a.status,'converged');assert(a.last.error<1e-6)});
t('SD vs CG',()=>{let a=run(8,10,'linear','zero','sd'),b=run(8,10,'linear','zero','cg');assert(b.last.k<a.last.k);assert.equal(a.status,'converged')});
t('cap',()=>{let a=run(16,1000,'linear','zero','sd',1);assert.equal(a.status,'cap');assert.equal(a.last.k,1)});
t('exact initial',()=>{let a=run(4,100,'cluster','exact','cg');assert.equal(a.last.k,0);assert.equal(a.last.error,0)});
t('invalid',()=>{assert.throws(()=>run(1,100,'linear','zero','cg'));assert.throws(()=>run(4,0,'linear','zero','cg'));assert.throws(()=>run(4,100,'linear','zero','bad'))});console.log(n+' passed')

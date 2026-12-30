const assert=require('node:assert/strict'),{solve,root}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function near(a,b){assert(Math.abs(a-b)<1e-9)}
t('roots',()=>{for(let Bi of [.01,.1,1,5])for(let k=0;k<8;k++){let l=root(Bi,k);assert(l>k*Math.PI&&l<k*Math.PI+Math.PI/2);near(l*Math.tan(l),Bi)}});
t('small Bi',()=>{let a=solve(.01,.5,16);assert(Math.abs(a.lumped-a.mean)<1e-4)});
t('finite reference convergence',()=>{let a=solve(5,.05,1),b=solve(5,.05,16);assert(!a.converged);assert(b.converged);assert(Math.abs(b.center-b.reference.center)<1e-10)});
t('mean quadrature',()=>{let a=solve(1,.1,16),sum=0,N=1000;for(let i=0;i<=N;i++)sum+=a.profile(i/N)*(i===0||i===N?1:i%2?4:2);near(sum/(3*N),a.mean)});
t('ordering',()=>{let a=solve(5,.2,32);assert(a.center>a.mean&&a.mean>a.surface)});
t('bounds',()=>{assert.throws(()=>solve(0,.1,16));assert.throws(()=>solve(1,0,16));assert.throws(()=>solve(1,.1,100))});console.log(n+' passed')

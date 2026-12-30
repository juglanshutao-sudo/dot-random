const assert=require('node:assert/strict'),{run,make,linear}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}
t('known spectrum',()=>{let a=make(.1,'rotated');for(let j=0;j<3;j++)for(let i=0;i<3;i++)assert(Math.abs(a.A[i].reduce((s,x,k)=>s+x*a.Q[k][j],0)-a.lambda[j]*a.Q[i][j])<1e-13)});
t('power dominant',()=>{let a=run(.5,'rotated',[1,.2,.1],'power');assert(a.status==='converged');assert(Math.abs(a.last.rho-1)<1e-9)});
t('RQI may target middle',()=>{let a=run(.01,'rotated',[.001,1,.002],'rqi');assert(a.status==='converged');assert(Math.abs(a.last.rho-.99)<1e-9);let b=run(.2,'rotated',[.001,1,.002],'rqi');assert.equal(b.status,'singular');assert(b.last.residual>b.tol)});
t('zero dominant exact diagonal',()=>{let a=run(.2,'diagonal',[0,1,.1],'power');assert(a.status==='converged');assert(Math.abs(a.last.rho-.8)<1e-9)});
t('singular honest',()=>assert.equal(linear([[0,0,0],[0,1,0],[0,0,2]],[1,1,1]),null));
t('invalid and cap',()=>{assert.throws(()=>run(.2,'rotated',[0,0,0],'rqi'));assert.equal(run(.001,'rotated',[1,1,1],'power',1).status,'cap')});console.log(n+' passed')

const assert=require('node:assert/strict'),{run}=require('./model.js');let n=0;
function t(name,f){f();console.log('PASS '+name);n++}
t('boundary and manufactured error',()=>{let a=run(8,'jacobi','zero',1e-8,10000);assert(a.converged);assert(a.error<.014);assert(a.grid.every((v,i)=>i<9||i%9===0||i%9===8||i>=72?v===0:true))});
t('GS work advantage fixed condition',()=>{let a=run(16,'jacobi','zero',1e-6),b=run(16,'gs','zero',1e-6);assert(b.sweeps<a.sweeps);assert(b.updates===b.sweeps*225)});
t('grid convergence',()=>{assert(run(16,'gs','zero',1e-8).error<run(8,'gs','zero',1e-8).error/3.8)});
t('cap explicit',()=>{let a=run(32,'jacobi','zero',1e-8,1);assert(!a.converged);assert(a.sweeps===1)});
t('invalid',()=>{for(let p of [[0,'gs','zero',1e-8],[8,'oops','zero',1e-8],[8,'gs','bad',1e-8],[8,'gs','zero',0]])assert.throws(()=>run(...p))});
t('different initial',()=>{assert(run(8,'gs','checker',1e-6).converged)});
console.log(n+' tests passed')

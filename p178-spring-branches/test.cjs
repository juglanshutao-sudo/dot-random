const assert=require('node:assert/strict'),{solve}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function neq(x,y){assert(Math.abs(x-y)<1e-8)}
t('series',()=>{let a=solve('series',[1,1,1,1],4);neq(a.keq,.25);a.springs.forEach(r=>neq(r.force,1))});
t('parallel',()=>{let a=solve('parallel',[1,2,3,4],2);neq(a.keq,10);neq(a.springs[3].force,8)});
t('mixed',()=>{let a=solve('mixed',[2,2,4,4],3);neq(a.keq,3);neq(a.springs[0].force,3);neq(a.springs[2].force,6)});
t('energy all',()=>{for(let t of ['series','parallel','mixed']){let a=solve(t,[13,17,21,34],-2);neq(a.energy,.5*a.force*-2)}});
t('zero displacement',()=>{let a=solve('mixed',[1,2,3,4],0);assert(a.energy===0)});
t('invalid',()=>{assert.throws(()=>solve('series',[1,0,2,3],0));assert.throws(()=>solve('x',[1,2,3,4],0));assert.throws(()=>solve('series',[1,2,3,4],NaN))});console.log(n+' passed')

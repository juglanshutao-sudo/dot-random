const assert=require('node:assert/strict'),{solve}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function close(a,b){assert(Math.abs(a-b)<1e-9)}
t('floating',()=>{let a=solve(1,1,1,500,1000,0,4,2,1);close(a.draft,.5);close(a.displaced,.5);close(a.level,1.125);close(a.overflow,0);assert.equal(a.mode,'float')});
t('center load',()=>{let a=solve(1,1,1,500,1000,200,4,2,1);close(a.draft,.7)});
t('spill',()=>{let a=solve(1,1,1,500,1000,0,4,1.05,1);close(a.overflow,.3);close(a.level,1.05)});
t('heavy',()=>{let a=solve(1,1,1,1500,1000,0,4,2,1);assert.equal(a.mode,'sink');assert.equal(a.level,null);assert(a.netFull<0)});
t('neutral and bottom',()=>{assert.equal(solve(1,1,1,1000,1000,0,4,2,1).mode,'neutral');assert.equal(solve(1,1,1,900,1000,0,4,.8,.2).mode,'outside')});
t('bad geometry',()=>{assert.throws(()=>solve(1,1,1,500,1000,0,1,2,1));assert.throws(()=>solve(1,1,1,500,0,0,4,2,1));assert.throws(()=>solve(1,1,1,500,1000,0,4,1,2))});console.log(n+' passed')

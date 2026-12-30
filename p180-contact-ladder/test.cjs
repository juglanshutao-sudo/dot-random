const assert=require('node:assert/strict'),{solve}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function near(a,b){assert(Math.abs(a-b)<1e-8)}
t('45 no load',()=>{let a=solve(4,45,100,0,.5,.5);near(a.wall,50);near(a.floor,100);assert(a.feasible)});
t('point load',()=>{let a=solve(4,45,100,100,1,.8);near(a.wall,150);near(a.floor,200);assert(a.feasible)});
t('infeasible',()=>assert(!solve(4,30,100,100,1,.1).feasible));
t('moment residual',()=>{let a=solve(3,64,175,12,.3,.9);near(a.moment,0);near(a.friction-a.wall,0)});
t('at base',()=>{let a=solve(4,45,100,100,0,.5);near(a.wall,50);near(a.floor,200)});
t('boundary',()=>{assert.throws(()=>solve(0,45,100,0,.5,.5));assert.throws(()=>solve(4,0,100,0,.5,.5));assert.throws(()=>solve(4,45,0,0,.5,.5));assert.throws(()=>solve(4,45,100,0,1.1,.5))});console.log(n+' passed')

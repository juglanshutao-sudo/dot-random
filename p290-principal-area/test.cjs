const assert=require('node:assert/strict'),{solve,rectangle}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function near(a,b){assert(Math.abs(a-b)<1e-9*Math.max(1,Math.abs(a),Math.abs(b)))}
t('rectangle',()=>{let a=rectangle(10,20,0);near(a.Ix,10*20**3/12);near(a.Iy,20*10**3/12)});
t('rotation 90',()=>{let a=solve(50,20,10,90);near(a.Ixr,20);near(a.Iyr,50);near(a.Ixyr,-10)});
t('principal',()=>{let a=solve(50,20,10,45),b=solve(50,20,10,a.theta);near(b.Ixr,a.max);near(b.Ixyr,0)});
t('trace',()=>{for(let t of [-90,-31,0,47,180]){let a=solve(5,10,-2,t);near(a.Ixr+a.Iyr,15);near(a.max+a.min,15)}});
t('isotropic',()=>{let a=solve(50,50,0,90);assert.equal(a.theta,null);near(a.Ixr,50);near(a.Ixyr,0)});
t('invalid',()=>{assert.throws(()=>solve(10,10,10,0));assert.throws(()=>solve(10,10,11,0));assert.throws(()=>rectangle(0,20,0))});console.log(n+' passed')

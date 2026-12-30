const assert=require('node:assert/strict'),{solve,point}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function near(a,b){assert(Math.abs(a-b)<1e-9*Math.max(1,Math.abs(a),Math.abs(b)))}
t('base point',()=>{let a=point(10,0);near(a.x,10);near(a.y,0);near(a.radius,10)});
t('pitch geometry',()=>{let a=solve(100,20,.4,1);near(a.rb,100*Math.cos(20*Math.PI/180));near(point(a.rb,a.tp).radius,100)});
t('string length',()=>{let a=point(50,1.2);near(Math.hypot(a.x-a.bx,a.y-a.by),60);near(a.bx*(a.x-a.bx)+a.by*(a.y-a.by),0)});
t('local angle',()=>{let a=point(10,1);near(a.alpha,45);near(a.radius,10*Math.SQRT2)});
t('zero pressure',()=>{let a=solve(10,0,0,.1);near(a.rb,10);near(a.tp,0)});
t('bounds',()=>{assert.throws(()=>solve(0,20,.4,1));assert.throws(()=>solve(10,90,.4,1));assert.throws(()=>solve(10,20,2,1))});console.log(n+' passed')

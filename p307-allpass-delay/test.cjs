const assert=require('node:assert/strict'),{solve}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function near(a,b){assert(Math.abs(a-b)<1e-9*Math.max(1,Math.abs(a),Math.abs(b)))}
t('DC',()=>{let a=solve(10,100,0);near(a.mag,1);near(a.phase,0);near(a.delay,.002)});
t('center',()=>{let a=solve(10,100,1/(2*Math.PI*.001));near(a.phase,-90);near(a.delay,.001);near(a.re,0);near(a.im,-1)});
t('unity',()=>{for(let f of [0,.001,1,1000,1e9]){let a=solve(100,1000,f);near(Math.hypot(a.re,a.im),1)}});
t('group derivative',()=>{let R=10,C=100,f=250,h=.001,a=solve(R,C,f),b=solve(R,C,f+h),c=solve(R,C,f-h);near(a.delay,-(b.phase-c.phase)*Math.PI/180/(2*h*2*Math.PI))});
t('extreme',()=>{let a=solve(1e6,1e6,1e9);assert(Number.isFinite(a.delay)&&a.delay>0);near(a.phase,-180)});
t('invalid',()=>{assert.throws(()=>solve(0,10,1));assert.throws(()=>solve(10,0,1));assert.throws(()=>solve(10,10,-1))});console.log(n+' passed')

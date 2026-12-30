const assert=require('node:assert/strict'),{solve}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function near(a,b){assert(Math.abs(a-b)<1e-9*Math.max(1,Math.abs(a),Math.abs(b)))}
t('energy identity',()=>{let a=solve(2,100,1000);near(.5*2*(a.omegaMax**2-a.omegaMin**2),1000);near(a.cs,(a.omegaMax-a.omegaMin)/a.omegaMean)});
t('zero',()=>{let a=solve(2,100,0);assert.equal(a.cs,0);near(a.omegaMin,100);near(a.omegaMax,100)});
t('small',()=>{let a=solve(2,100,.001);near(a.cs,a.approx);assert(a.cs>0)});
t('limit',()=>{let a=solve(2,100,20000);assert.equal(a.omegaMin,0);near(a.cs,2)});
t('invalid energy',()=>assert.equal(solve(2,100,20001).status,'impossible'));
t('bounds',()=>{assert.throws(()=>solve(0,100,1));assert.throws(()=>solve(1,0,1));assert.throws(()=>solve(1,100,-1))});t('decimal energy boundary',()=>{for(let [I,w0,d] of [[.2,.1,.002],[.1,.2,.004]]){let a=solve(I,w0,d);assert.equal(a.status,'stops');assert.equal(a.Emin,0);assert.equal(a.omegaMin,0)}let a=solve(.2,.1,.0019999999999999996);assert.equal(a.status,'valid');assert.equal(a.Emin,2e-19);assert(a.omegaMin>0);assert.equal(solve(.2,.1,.0020000000000000005).status,'impossible');assert.equal(solve(2,100,19999.999999999996).Emin,2e-12)});console.log(n+' passed')

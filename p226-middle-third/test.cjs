const assert=require('node:assert/strict'),{solve}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function close(a,b){assert(Math.abs(a-b)<1e-8*Math.max(1,Math.abs(a),Math.abs(b)))}
t('central',()=>{let a=solve(3,2,600,0);close(a.left,100);close(a.right,100);close(a.total,600)});
t('middle third boundary',()=>{let a=solve(3,2,600,.5);close(a.left,0);close(a.right,200);assert.equal(a.mode,'full')});
t('triangle',()=>{let a=solve(3,2,600,1);close(a.width,1.5);close(a.right,400);close(a.moment,600)});
t('mirror',()=>{let a=solve(3,2,600,-1);close(a.left,400);close(a.moment,-600)});
t('edge impossible',()=>{assert.equal(solve(3,2,600,1.5).mode,'none');assert.equal(solve(3,2,600,2).total,null)});
t('bounds',()=>{assert.throws(()=>solve(0,2,600,0));assert.throws(()=>solve(3,2,0,0));assert.throws(()=>solve(3,2,600,NaN))});t('decimal boundary',()=>{for(let [B,e] of [[.6,.1],[.3,.05]]){let a=solve(B,2,600,e);assert.equal(a.mode,'full');assert.equal(a.left,0);assert.equal(solve(B,2,600,e+1e-10).mode,'partial');assert.equal(solve(B,2,600,-e).right,0)}});console.log(n+' passed')

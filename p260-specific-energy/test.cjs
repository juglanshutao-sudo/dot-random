const assert=require('node:assert/strict'),{solve}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function close(a,b){assert(Math.abs(a-b)<1e-9*Math.max(1,Math.abs(a),Math.abs(b)))}
t('critical',()=>{let a=solve(2,3,1);let b=solve(2,3,a.Ec);assert.equal(b.mode,'critical');close(b.roots[0].Fr,1)});
t('two',()=>{let a=solve(2,3,2);assert.equal(a.mode,'two');assert(a.roots[0].Fr>1);assert(a.roots[1].Fr<1);a.roots.forEach(r=>close(r.E,2))});
t('none',()=>assert.equal(solve(2,3,.01).mode,'none'));
t('near critical',()=>{let a=solve(2,3,1),b=solve(2,3,a.Ec*(1+1e-10));assert.equal(b.mode,'two');assert(b.roots[0].y<a.yc&&b.roots[1].y>a.yc)});
t('extreme',()=>{let a=solve(100,.001,10000);assert.equal(a.mode,'two');a.roots.forEach(r=>close(r.E,10000))});
t('invalid',()=>{assert.throws(()=>solve(0,3,2));assert.throws(()=>solve(2,0,2));assert.throws(()=>solve(2,3,0))});console.log(n+' passed')

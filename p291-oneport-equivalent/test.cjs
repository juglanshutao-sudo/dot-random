const assert=require('node:assert/strict'),{solve}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function near(a,b){assert(Math.abs(a-b)<1e-9*Math.max(1,Math.abs(a),Math.abs(b)))}
t('Th values',()=>{let a=solve(12,10,20,5,10,'load');near(a.Vth,8);near(a.Rth,5+20/3)});
t('three models',()=>{let a=solve(12,10,20,5,10,'load');for(let r of a.models){near(r.I,a.models[0].I);near(r.V,a.models[0].V);near(r.P,a.models[0].P)}});
t('open',()=>{let a=solve(-12,10,20,5,1,'open');for(let r of a.models){near(r.I,0);near(r.V,a.Vth);near(r.P,0)}});
t('short',()=>{let a=solve(12,10,20,5,1,'short');for(let r of a.models){near(r.I,a.In);near(r.V,0);near(r.P,0)}});
t('zero source',()=>{let a=solve(0,1,2,3,4,'load');a.models.forEach(r=>near(r.P,0))});
t('invalid',()=>{assert.throws(()=>solve(12,0,20,5,10,'load'));assert.throws(()=>solve(12,10,20,5,0,'load'));assert.throws(()=>solve(12,10,20,5,10,'bad'))});console.log(n+' passed')

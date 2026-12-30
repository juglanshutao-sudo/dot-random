const assert=require('node:assert/strict'),{solve}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function near(a,b){assert(Math.abs(a-b)<1e-8*Math.max(1,Math.abs(a),Math.abs(b)))}
t('cusp',()=>{let a=solve(.2,1,0,5);near(a.x,0);near(a.y,0);near(a.speed,0);assert.equal(a.kind,'cycloid')});
t('curtate',()=>{let a=solve(.2,.5,0,5);near(a.y,.1);near(a.vx,.5);assert.equal(a.kind,'curtate')});
t('prolate',()=>{let a=solve(.2,1.5,0,5);near(a.y,-.1);near(a.vx,-.5);assert.equal(a.kind,'prolate')});
t('one turn',()=>{let a=solve(.2,1,360,5);near(a.x,.4*Math.PI);near(a.y,0);near(a.speed,0)});
t('derivative',()=>{let a=solve(.5,1.3,45,2),h=1e-5,b=solve(.5,1.3,45+h,2),c=solve(.5,1.3,45-h,2);near(a.vx,(b.x-c.x)/(2*h*Math.PI/180)*2);near(a.vy,(b.y-c.y)/(2*h*Math.PI/180)*2)});
t('bounds',()=>{assert.throws(()=>solve(0,1,0,1));assert.throws(()=>solve(1,-1,0,1));assert.throws(()=>solve(1,1,721,1))});console.log(n+' passed')

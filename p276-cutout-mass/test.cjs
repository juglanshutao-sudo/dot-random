const assert=require('node:assert/strict'),{solve}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function close(a,b){assert(Math.abs(a-b)<1e-9*Math.max(1,Math.abs(a),Math.abs(b)))}
const args=[200,100,10,10,50,50,20,20,150,50];
t('mass and centroid',()=>{let a=solve(...args);close(a.mass,10*(.2*.1-Math.PI*.01**2-.02*.02));close(a.cy,.05);assert(a.cx<.1)});
t('parallel axis',()=>{let a=solve(...args);close(a.Jo,a.Jc+a.mass*(a.cx*a.cx+a.cy*a.cy));close(a.Jc,a.Ix+a.Iy)});
t('hole subtraction',()=>{let a=solve(...args);assert(a.parts[1].mass<0&&a.parts[2].mass<0);assert(a.mass<a.parts[0].mass)});
t('circle outside',()=>assert.throws(()=>solve(200,100,10,20,10,50,20,20,150,50)));
t('overlap',()=>assert.throws(()=>solve(200,100,10,10,50,50,20,20,50,50)));
t('positive bounds',()=>{assert.throws(()=>solve(200,100,0,10,50,50,20,20,150,50));assert.throws(()=>solve(200,100,10,10,50,50,0,20,150,50))});console.log(n+' passed')

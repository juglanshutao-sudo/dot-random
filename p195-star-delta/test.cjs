const assert=require('node:assert/strict'),{solve}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function close(a,b){assert(Math.abs(a-b)<1e-7*Math.max(1,Math.abs(a),Math.abs(b)))}
t('balanced',()=>{let a=solve('Y',[10,10,10],[1,2,3]);a.delta.forEach(x=>close(x,30))});
t('roundtrip',()=>{let a=solve('Y',[1,2,3],[1,2,3]),b=solve('D',a.delta,[1,2,3]);b.star.forEach((x,i)=>close(x,i+1))});
t('port measurements',()=>{let a=solve('D',[10,20,30],[1,-2,3]);a.pairs.forEach(r=>close(r.y,r.d))});
t('node voltages',()=>{let a=solve('Y',[1,3,7],[11,-4,2]);a.iy.forEach((x,i)=>close(x,a.id[i]));close(a.iy.reduce((s,x)=>s+x,0),0)});
t('equal terminal voltages',()=>{let a=solve('D',[2,3,4],[1,1,1]);a.id.forEach(x=>close(x,0));a.iy.forEach(x=>close(x,0))});
t('invalid',()=>{assert.throws(()=>solve('Y',[0,1,1],[1,2,3]));assert.throws(()=>solve('D',[1,1,1],[NaN,2,3]));assert.throws(()=>solve('x',[1,1,1],[1,2,3]))});t('high common-mode and extreme ratio',()=>{let a=solve('D',[.01,.01,1e6],[100,100,100]);a.iy.forEach(x=>assert.equal(x,0));let b=solve('D',[.01,.01,1e6],[100,100,99]);b.iy.forEach((x,i)=>assert(Math.abs(x-b.id[i])<1e-10));});console.log(n+' passed')

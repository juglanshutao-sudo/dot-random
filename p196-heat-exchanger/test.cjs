const assert=require('node:assert/strict'),{solve,eff}=require('./model.js');let n=0;function t(s,f){f();console.log('PASS '+s);n++}function close(a,b){assert(Math.abs(a-b)<1e-9*Math.max(1,Math.abs(a),Math.abs(b)))}
t('balanced',()=>{close(eff('counter',1,1),.5);close(eff('parallel',1,1),(1-Math.exp(-2))/2)});
t('no UA',()=>{let a=solve('counter',80,20,2,1,0);close(a.Q,0);close(a.hot,80);close(a.cold,20)});
t('zero drive',()=>{let a=solve('parallel',30,30,2,1,5);close(a.Q,0);close(a.hot,30);close(a.cold,30)});
t('energy',()=>{for(let m of ['counter','parallel']){let a=solve(m,80,20,2,1,3);close(2*(80-a.hot),a.Q);close(1*(a.cold-20),a.Q);assert(a.epsilon<=1)}});
t('near equal',()=>{close(eff('counter',3,1-1e-12),.75);assert(eff('counter',4,.7)>eff('parallel',4,.7))});
t('invalid',()=>{assert.throws(()=>solve('counter',20,80,1,1,1));assert.throws(()=>solve('counter',80,20,0,1,1));assert.throws(()=>solve('bad',80,20,1,1,1))});console.log(n+' passed')

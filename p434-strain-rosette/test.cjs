const assert=require('node:assert/strict'),M=require('./model');let count=0;function c(a,b,eps=1e-8){assert.ok(Math.abs(a-b)<eps,JSON.stringify({a,b}));count++}
for(let mode of ['rect','delta'])for(let x of [-100,0,500])for(let y of [-500,0,200])for(let g of [-300,0,400]){
 const angles=mode==='rect'?[0,45,90]:[0,60,120],v=angles.map(t=>M.forward(x,y,g,t)),z=M.solve(mode,...v,200,.3);
 c(z.x,x);c(z.y,y);c(z.g,g);c(z.e1+z.e2,x+y);c(z.e1*z.e2,x*y-g*g/4);if(z.t!==null)c(M.forward(x,y,g,z.t),z.e1);
 for(let b of z.back)c(b.res,0);
 c(z.sx/200*.001*1e6-.3*z.sy/200*.001*1e6,x,1e-7);
}
let z=M.solve('rect',100,100,100,200,.3);assert.equal(z.t,null);count++;
for(let args of [['wrong',0,0,0,200,.3],['rect',10001,0,0,200,.3],['rect',0,0,0,0,.3],['rect',0,0,0,200,.5]]){assert.throws(()=>M.solve(...args));count++}
console.log('PASS',count,'assertions; 54 tensor inversions, trace/determinant, principal direction, stress, isotropy, invalid');

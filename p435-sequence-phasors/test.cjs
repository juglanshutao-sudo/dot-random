const assert=require('node:assert/strict'),M=require('./model');let count=0;function c(a,b,eps=1e-8){assert.ok(Math.abs(a-b)<eps,JSON.stringify({a,b}));count++}
for(let [v,want] of [[[100,0,100,-120,100,120],[0,100,0]],[[100,0,100,120,100,-120],[0,0,100]],[[100,30,100,30,100,30],[100,0,0]],[[100,0,0,0,0,0],[100/3,100/3,100/3]],[[0,0,0,0,0,0],[0,0,0]]]){
 let z=M.solve(...v);[z.zero,z.positive,z.negative].forEach((q,i)=>c(M.mag(q),want[i]));c(z.res,0);
}
for(let i=0;i<200;i++){const v=[i*30,i-100,10000-i*30,120-i,4*i,(-2*i)%360];let z=M.solve(...v);c(z.res,0);let p=z.v.reduce((a,b)=>a+M.mag(b)**2,0),q=3*[z.zero,z.positive,z.negative].reduce((a,b)=>a+M.mag(b)**2,0);c(p,q,2e-7);c(z.groups[1][1][0],-.5*z.positive[0]+Math.sqrt(3)/2*z.positive[1]);}
for(let v of [[-1,0,1,0,1,0],[10001,0,1,0,1,0],[1,361,1,0,1,0],[1,0,NaN,0,1,0]]){assert.throws(()=>M.solve(...v));count++}
console.log('PASS',count,'assertions; 5 exact presets, 200 reconstruct/energy/phase checks, invalid');

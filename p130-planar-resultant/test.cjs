const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js'),p=(x,y,Fx,Fy)=>({x,y,Fx,Fy});
const near=(x,y)=>a.ok(Math.abs(x-y)<1e-9*Math.max(1,Math.abs(y)),x+' != '+y);
t('single force 3-4',()=>{let d=m.solve([p(2,1,3,4)],{x:0,y:0},0);near(d.mag,5);near(d.M,5);near(d.line.x*4-d.line.y*3,5)});
t('pure couple independent of reference',()=>{for(let ref of [{x:0,y:0},{x:4,y:3}]){let d=m.solve([p(0,0,0,-10),p(2,0,0,10)],ref,5);a.equal(d.kind,'纯力偶');near(d.M,25);a.equal(d.line,null)}});
t('balanced force system',()=>{let d=m.solve([p(0,0,5,0),p(2,0,-5,0)],{x:1,y:1},0);a.equal(d.kind,'平衡');near(d.M,0)});
t('reference translation and free couple',()=>{let a0=m.solve([p(2,3,5,4),p(-1,2,-2,3)],{x:0,y:0},8),d=m.solve([p(2,3,5,4),p(-1,2,-2,3)],{x:4,y:-2},8);near(d.M,a0.M-4*a0.Ry-2*a0.Rx);near(d.residual,0)});
t('line checked and signed moment',()=>{let d=m.solve([p(1,4,7,-3)],{x:-2,y:2},-5);near((d.line.x+2)*d.Ry-(d.line.y-2)*d.Rx,d.M)});
t('invalid input',()=>{for(let rows of [[],[p('',1,2,3)],[p(21,1,2,3)]])a.throws(()=>m.solve(rows,{x:0,y:0},0));a.throws(()=>m.solve([p(0,0,0,0)],{x:0,y:0},Infinity))});

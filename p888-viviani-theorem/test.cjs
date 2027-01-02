const assert=require('node:assert/strict'), C=require('./core.js');
let max=0;for(let side of [2,5,11]){const v=C.vertices(side);for(let i=-50;i<=50;i++)for(let j=-25;j<=45;j++){const p={x:i*side/20,y:j*side/20};let z=C.distances(v,p);let h=Math.sqrt(3)/2*side;max=Math.max(max,Math.abs(z.reduce((a,b)=>a+b.d,0)-h));for(const q of z){let dv={x:p.x-q.foot.x,y:p.y-q.foot.y};assert.ok(Math.abs(Math.hypot(dv.x,dv.y)-Math.abs(q.d))<1e-10);assert.ok(Math.abs(q.cross)<1e-9);}}}
let v=C.vertices(8),z=C.distances(v,{x:4,y:-1});assert.ok(z.some(q=>q.d<0));assert.ok(z.reduce((a,b)=>a+Math.abs(b.d),0)>Math.sqrt(3)*4);
assert.ok(max<1e-10,max);console.log('21513 interior/exterior points check signed sum and perpendicular feet; max error',max)

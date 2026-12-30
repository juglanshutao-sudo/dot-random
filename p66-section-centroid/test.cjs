const test=require('node:test'),assert=require('node:assert/strict'),m=require('./model.js');
const near=(a,b)=>assert.ok(Math.abs(a-b)<1e-7*Math.max(1,Math.abs(b)),a+' vs '+b);
const p=(type,x,y,w,h,sign=1)=>({type,x,y,w,h,sign});
test('rectangle',()=>{let d=m.solve([p('rect',2,4,8,6)]);near(d.A,48);near(d.x,6);near(d.y,7);near(d.Ix,144);near(d.Iy,256);near(d.Ixy,0)});
test('circle',()=>{let d=m.solve([p('circle',0,0,10,10)]);near(d.A,25*Math.PI);near(d.Ix,Math.PI*625/4);near(d.Iy,d.Ix)});
test('triangle',()=>{let d=m.solve([p('tri',0,0,6,9)]);near(d.A,27);near(d.x,2);near(d.y,3);near(d.Ix,121.5);near(d.Iy,54);near(d.Ixy,-40.5)});
test('equal rectangles parallel axis',()=>{let d=m.solve([p('rect',0,0,2,2),p('rect',2,0,2,2)]);near(d.x,2);near(d.Ix,4*8/12);near(d.Iy,2*64/12)});
test('symmetric drilled hole',()=>{let d=m.solve([p('rect',0,0,10,10),p('circle',4,4,2,2,-1)]);near(d.x,5);near(d.A,100-Math.PI);near(d.Ix,10000/12-Math.PI/4)});
test('reject unsafe geometry',()=>{for(let a of [[p('rect',0,0,10,10),p('rect',5,5,10,10)],[p('rect',0,0,10,10),p('circle',0,4,2,2,-1)],[p('circle',0,0,10,10,-1)],[p('circle',0,0,2,3)],[p('tri','',0,2,3)]])assert.throws(()=>m.solve(a))});

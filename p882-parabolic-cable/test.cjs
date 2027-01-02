const assert=require('node:assert/strict'); const M=require('./model.js');let n=0;let max=0;
function near(a,b,t=1e-9){n++;max=Math.max(max,Math.abs(a-b));assert.ok(Math.abs(a-b)<=t*Math.max(1,Math.abs(b)),a+' != '+b)}
for(let L of [8,20,60])for(let h of [.5,1.5,4])for(let w of [.5,2,7]){
 const r=M.solve(L,h,w);near(r.H*8*h,w*L*L);near(r.RA+r.RB,w*L);near(r.RA*L,w*L*L/2);
 near(r.at(0).y,h);near(r.at(L).y,h);near(r.at(L/2).y,0);near(r.at(L/2).T,r.H);
 let S=0;for(let i=0;i<=2000;i++){let q=r.at(i*L/2000);S+=(i===0||i===2000?1:i%2?4:2)*Math.hypot(1,q.slope)}near(S*L/6000,r.length,1e-10);
 for(const t of [0,.12,.3,.5,.9,1]){
 let a=r.at(L*t),b=r.at(L*(1-t));
 near(a.y,b.y);near(a.T,b.T);near(a.V,-b.V);near(a.V+r.RA,w*t*L);near(a.T,Math.hypot(r.H,a.V));near(a.slope,a.V/r.H);if(t>0&&t<1){let dx=L*1e-6;near((r.at(t*L+dx).y-r.at(t*L-dx).y)/(2*dx),a.slope,1e-8)}
 }
}
assert.throws(()=>M.solve(0,1,2));assert.throws(()=>M.solve(5,0,1));assert.throws(()=>M.solve(5,1,-1));n+=3;
console.log('PASS',n,'checks; max absolute numerical comparison error',max);

const assert=require('node:assert/strict');const M=require('./model.js');let n=0,max=0;
function near(a,b,t=1e-9){n++;max=Math.max(max,Math.abs(a-b));assert.ok(Math.abs(a-b)<=t*Math.max(1,Math.abs(b)),a+' != '+b)}
for(const A of [280,295,310])for(const B of [270,300,330])for(const alpha of [.02,.04,.06])for(const R of [.8,1.6,3])for(const K of [.2,1,2])for(const I of [-4,-.3,0,.3,4]){
 const p=M.solve({A,B,alpha,R,K,I});
 near(p.Qb-p.Qa,p.P);near(p.P,p.V*I);near(p.V,alpha*(B-A)+R*I);near(p.joule,R*I*I);near(p.conduction,K*(B-A));near(p.Qa,p.peltierA-p.joule/2-p.conduction);near(p.Qb,p.peltierB+p.joule/2-p.conduction);
 const entropy=R*I*I/2*(1/A+1/B)+K*(B-A)**2/(A*B);
 near(p.entropy,entropy);assert.ok(p.entropy>=-1e-10);n++;
 if(I===0){near(p.Qa,-K*(B-A));near(p.Qb,p.Qa);near(p.P,0);assert.equal(p.cop,null);n++;}
 if(p.P>0&&p.Qa>0){near(p.cop,p.Qa/p.P);if(B>A)assert.ok(p.cop<=A/(B-A));n++}else{assert.equal(p.cop,null);n++;}
 const v=M.solve({A,B,alpha,R,K,I:p.Iopt});if(I!==p.Iopt)assert.ok(v.Qa>=p.Qa-1e-9);n++;
}
assert.throws(()=>M.solve({A:0,B:300,alpha:.02,R:1,K:.5,I:2}));assert.throws(()=>M.solve({A:280,B:300,alpha:.02,R:0,K:.5,I:2}));n+=2;
console.log('PASS',n,'checks; max absolute numerical comparison error',max);

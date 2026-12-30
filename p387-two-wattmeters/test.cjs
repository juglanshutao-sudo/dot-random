const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('功率因数1',()=>{let z=M.solve(100,2,0);a.equal(z.W1,z.W2);a.ok(Math.abs(z.P-200*Math.sqrt(3))<1e-12);a.equal(z.Q,0)});
t('临界负读数',()=>{let z=M.solve(100,2,60);a.equal(z.W1,0);a.ok(M.solve(100,2,60.00000000000001).W1<0)});
t('容性互换',()=>{let a1=M.solve(100,2,70),a2=M.solve(100,2,-70);a.equal(a1.W1,a2.W2);a.equal(a1.W2,a2.W1);a.equal(a1.Q,-a2.Q)});
t('纯无功',()=>{let z=M.solve(100,2,90);a.equal(z.P,0);a.equal(z.W1,-z.W2)});
t('功率校验',()=>{let z=M.solve(380,10,40);a.ok(Math.abs(z.W1+z.W2-z.P)<1e-10);a.ok(Math.abs(Math.sqrt(3)*(z.W2-z.W1)-z.Q)<1e-10)});
t('非法',()=>{a.throws(()=>M.solve(-1,1,1));a.throws(()=>M.solve(1,1,91))});

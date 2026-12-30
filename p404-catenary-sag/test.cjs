const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('给定参数反解',()=>{let a0=3,L=6,s=2*a0*Math.sinh(L/(4*a0))**2,z=M.solve(L,s,2);a.ok(Math.abs(z.a/a0-1)<1e-14)});
t('端点垂度',()=>{let z=M.solve(10,2,1);a.ok(Math.abs(M.height(z,5)-2)<1e-13);a.equal(M.height(z,0),0)});
t('弧长及力平衡',()=>{let z=M.solve(10,2,5);a.ok(z.length>10);a.ok(Math.abs(z.end-Math.hypot(z.H,z.w*z.length/2))<1e-12)});
t('浅垂极限',()=>{let z=M.solve(100,.0001,1);a.ok(Math.abs(z.a/(100*100/(8*.0001))-1)<1e-10)});
t('深垂',()=>{let z=M.solve(10,20,2);a.ok(z.length>40&&z.end>z.H)});
t('非法',()=>{a.throws(()=>M.solve(10,0,1));a.throws(()=>M.solve(10,21,1))});
t('十进制垂度范围',()=>{a.doesNotThrow(()=>M.solve(.03,3e-8,1));a.throws(()=>M.solve(.03,2.999999999999999e-8,1))});

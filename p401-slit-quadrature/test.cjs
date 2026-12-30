const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('中心全亮',()=>{let z=M.solve(10,0,4);a.equal(z.exact,1);a.equal(z.mid.I,1);a.equal(z.trap.I,1)});
t('整数暗纹',()=>{let z=M.solve(10,1,32);a.equal(z.exact,0);a.ok(z.mid.I<1e-28&&z.trap.I<1e-28)});
t('离散混叠',()=>{let z=M.solve(20,8,8);a.equal(z.exact,0);a.ok(z.mid.I>.999999999&&z.trap.I>.999999999)});
t('对称',()=>{let x=M.solve(10,2.5,16),y=M.solve(10,-2.5,16);a.equal(x.exact,y.exact);a.ok(Math.abs(x.mid.I-y.mid.I)<1e-14)});
t('细化精度',()=>{let a1=M.solve(10,2.5,8),a2=M.solve(10,2.5,128);a.ok(a2.mid.err<a1.mid.err&&a2.trap.err<a1.trap.err)});
t('非法',()=>{a.throws(()=>M.solve(3,4,8));a.throws(()=>M.solve(10,1,2))});
t('极小归一角',()=>a.equal(M.solve(10,5e-324,4).amp,1));

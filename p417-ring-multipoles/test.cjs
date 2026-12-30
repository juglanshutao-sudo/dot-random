const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('轴线上解析',()=>{let z=M.solve(2,0,16);a.ok(Math.abs(z.ref-1/Math.sqrt(5))<1e-14)});
t('四极方向',()=>{let z=M.solve(10,0,16);a.ok(z.quad<z.mono);let p=M.solve(10,90,16);a.ok(p.quad>p.mono)});
t('远场四极更准样例',()=>{let z=M.solve(10,30,16);a.ok(z.quadErr<z.monoErr)});
t('近域细化',()=>{let a1=M.solve(1.2,90,8),a2=M.solve(1.2,90,128);a.ok(a2.numericErr<a1.numericErr)});
t('远场有限',()=>{let z=M.solve(1000,90,4096);a.ok(z.ref>0&&Math.abs(z.ref-z.mono)<1e-8)});
t('非法',()=>{a.throws(()=>M.solve(1,90,16));a.throws(()=>M.solve(2,91,16))});

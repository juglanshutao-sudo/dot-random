const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('近轴会聚',()=>{let z=M.solve(10,1,1.5,.001);a.ok(Math.abs(z.focus/z.paraxial-1)<1e-6);a.equal(z.paraxial,30)});
t('发散',()=>{let z=M.solve(10,1.5,1,.3);a.ok(z.focus<0&&z.paraxial<0)});
t('全反射',()=>{let z=M.solve(10,1.5,1,.8);a.equal(z.state,'TIR');a.equal(z.focus,null)});
t('临界及相邻',()=>{a.equal(M.solve(10,2,1,.5).state,'critical');a.equal(M.solve(10,2,1,.5000000000000001).state,'TIR');a.equal(M.solve(10,2,1,.49999999999999994).state,'transmitted')});
t('同折射率',()=>{let z=M.solve(10,1.5,1.5,.5);a.equal(z.state,'straight');a.equal(z.focus,null)});
t('方向单位',()=>{let z=M.solve(10,1,1.5,.9);a.ok(Math.abs(Math.hypot(z.dx,z.dy)-1)<1e-14)});
t('非法',()=>{a.throws(()=>M.solve(0,1,1.5,.1));a.throws(()=>M.solve(10,1,1.5,1))});

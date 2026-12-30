const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('初值与无阻尼',()=>{let z=M.solve(0,1,.02);a.equal(z.settle,null);a.equal(z.overshoot,1);a.equal(M.response(z,0),0);a.equal(M.response(z,Math.PI),2)});
t('临界误差',()=>{let z=M.solve(1,2,.02);a.ok(Math.abs(M.err(1,1)-2/Math.E)<1e-14);a.equal(z.overshoot,0)});
t('欠阻尼峰值',()=>{let z=M.solve(.5,2,.02);a.ok(Math.abs(z.overshoot-Math.exp(-Math.PI/Math.sqrt(3)))<1e-14);a.ok(Math.abs(M.response(z,z.peak)-1-z.overshoot)<1e-14)});
t('持久带',()=>{for(let damping of [.01,.2,.7,1,2,10]){let z=M.solve(damping,2,.02);a.ok(Math.abs(Math.abs(M.err(damping,z.settle*2))-.02)<1e-10);for(let i=1;i<2000;i++)a.ok(Math.abs(M.err(damping,z.settle*2+i*.05))<=.0200000001)}});
t('临界邻近',()=>{let a1=M.solve(.9999999999999999,1,.02),a2=M.solve(1.0000000000000002,1,.02);a.ok(Math.abs(a1.settle-a2.settle)<1e-6)});
t('非法',()=>{a.throws(()=>M.solve(-1,1,.02));a.throws(()=>M.solve(.5,0,.02));a.throws(()=>M.solve(.5,1,0))});
t('近极值规范十进制分支',()=>{let a1=M.solve(.6,1,.09478022484215486);a.equal(a1.lastExtreme,0);a.ok(a1.settle<3);let a2=M.solve(.9,1,.001523755820519411);a.equal(a2.lastExtreme,1);a.ok(a2.settle>=Math.PI/Math.sqrt(1-.9*.9))});
t('近临界峰时和下溢',()=>{let z=M.solve(.9999999999999999,100,.02);a.ok(Math.abs(z.peak/(Math.PI/(100*1.414213562373095e-8))-1)<1e-12);a.equal(z.overshootUnderflow,true)});

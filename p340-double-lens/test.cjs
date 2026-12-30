const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('接触双透镜',()=>{let z=M.solve(10,10,0,10);a.equal(z.bfl,5);a.equal(z.image,10);a.equal(z.mag,-1)});
t('无焦双透镜',()=>{let z=M.solve(5,10,15,5);a.equal(z.C,0);a.equal(z.bfl,null);a.equal(z.D,-.5)});
t('虚实判定',()=>{let z=M.solve(10,10,0,2);a.ok(z.image<0&&z.mag>0)});
t('无限远物像',()=>{let z=M.solve(10,10,0,5);a.equal(z.image,null);a.equal(z.mag,null)});
t('十进制无焦与微偏差',()=>{a.equal(M.solve(.1,.2,.3,1).C,0);a.notEqual(M.solve(.1,.2,.30000000000000004,1).C,0)});
t('光线相符',()=>{let z=M.solve(5,-8,4,20),r=M.ray(z,2,.003);a.ok(Math.abs(r.y-(z.A*2+z.B*.003))<1e-12);a.ok(Math.abs(r.theta-(z.C*2+z.D*.003))<1e-12)});
t('非法输入',()=>{a.throws(()=>M.solve(0,10,5,2));a.throws(()=>M.solve(1,1,-1,1))});

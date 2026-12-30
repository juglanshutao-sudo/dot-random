const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('等摩尔',()=>{let z=M.solve(1,1,300,'different');a.ok(Math.abs(z.S-2*M.R*Math.log(2))<1e-14)});
t('相同气体',()=>{let z=M.solve(1,2,300,'same');a.equal(z.S,0);a.equal(z.G,0)});
t('单组分',()=>{let z=M.solve(1,0,300,'different');a.equal(z.S,0);a.equal(z.x2,0)});
t('极端比例',()=>{let z=M.solve(1e9,1e-12,300,'different');a.ok(z.S1>0&&z.S2>0&&z.S>0)});
t('对称',()=>a.equal(M.solve(2,3,300,'different').S,M.solve(3,2,300,'different').S));
t('非法',()=>{a.throws(()=>M.solve(0,0,300,'different'));a.throws(()=>M.solve(1,1,0,'same'))});

const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('基准几何',()=>{let z=M.solve(4,2,2,1,1,1000);a.equal(z.volume,8);a.equal(z.KB,.5);a.ok(Math.abs(z.BM-1/3)<1e-14);a.ok(z.GM<0)});
t('精确中性及近邻',()=>{let z=M.solve(4,6,10,2,2.5,1000);a.equal(z.GM,0);a.equal(z.state,'neutral');a.equal(M.solve(4,6,10,2,2.5000000000000004,1000).state,'unstable')});
t('低重心',()=>a.equal(M.solve(4,2,2,1,.1,1000).state,'stable'));
t('纵向稳心不同',()=>{let z=M.solve(10,2,2,1,.5,1000);a.ok(z.BML>z.BM)});
t('体积与隐含质量',()=>a.equal(M.solve(4,2,2,1,1,900).mass,7200));
t('非法吃水',()=>{a.throws(()=>M.solve(4,2,2,2,1,1000));a.throws(()=>M.solve(4,2,2,0,1,1000))});

const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('双正交',()=>a.equal(M.solve(1,'unpolarized',0,[0,90]).out,0));
t('三片悖论',()=>a.ok(Math.abs(M.solve(1,'unpolarized',0,[0,45,90]).out-.125)<1e-15));
t('线偏输入',()=>a.equal(M.solve(2,'linear',0,[0,180]).out,2));
t('线偏正交',()=>a.equal(M.solve(2,'linear',90,[0,30]).out,0));
t('十进制正交及近邻',()=>{a.equal(M.factor(.1,90.1),0);a.ok(M.factor(.1,90.10000000000001)>0)});
t('非法',()=>{a.throws(()=>M.solve(-1,'linear',0,[0,40]));a.throws(()=>M.solve(1,'linear',0,[0,400]));a.throws(()=>M.solve(1,'linear',0,[0]))});

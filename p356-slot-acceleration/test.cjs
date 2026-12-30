const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('匀角速向外滑',()=>{let z=M.solve(2,0,3,0,1,0);a.deepEqual(z.relative,[0,0]);a.deepEqual(z.centripetal,[-18,0]);a.deepEqual(z.coriolis,[0,6]);a.deepEqual(z.total,[-18,6])});
t('角加速度',()=>{let z=M.solve(2,0,0,3,0,1);a.deepEqual(z.euler,[0,6]);a.deepEqual(z.total,[1,6])});
t('反向滑动',()=>{let z=M.solve(2,90,3,0,-1,0);a.ok(Math.abs(z.coriolis[0]-6)<1e-12);a.ok(Math.abs(z.total[1]+18)<1e-12)});
t('中心非零科氏',()=>{let z=M.solve(0,0,2,1,3,0);a.deepEqual(z.total,[0,12])});
t('零转速',()=>{let z=M.solve(1,180,0,0,2,3);a.deepEqual(z.total,[-3,0])});
t('非法',()=>{a.throws(()=>M.solve(-1,0,1,0,1,0));a.throws(()=>M.solve(1,361,1,0,1,0))});

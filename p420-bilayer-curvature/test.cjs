const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('同膨胀零曲率',()=>{let z=M.solve(100,70,1,2,12,12,100,1);a.equal(z.kappa,0);a.ok(z.rows.every(r=>r.N===0&&r.M===0))});
t('等刚度等厚',()=>{let z=M.solve(100,100,1,1,10,20,100,1);a.ok(Math.abs(z.kappa-.00075)<1e-14);a.equal(z.ybar,0)});
t('力矩平衡',()=>{let z=M.solve(200,50,2,3,12,24,100,5);a.ok(Math.abs(z.Nres)<1e-9&&Math.abs(z.Mres)<1e-9)});
t('温差反号',()=>{let p=M.solve(200,50,2,3,12,24,100,5),q=M.solve(200,50,2,3,12,24,-100,5);a.equal(q.kappa,-p.kappa)});
t('相邻膨胀系数',()=>{let z=M.solve(100,100,1,1,.1,.10000000000000002,100,1);a.ok(Math.abs(z.kappa/1.5e-21-1)<1e-14)});
t('非法',()=>{a.throws(()=>M.solve(0,50,2,3,12,24,100,5));a.throws(()=>M.solve(1,50,0,3,12,24,100,5))});

const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('同电容一充一空',()=>{let z=M.solve(10,10,10,0);a.equal(z.v,5);a.equal(z.initial,500);a.equal(z.final,250);a.equal(z.loss,250)});
t('反向抵消',()=>{let z=M.solve(10,20,10,-5);a.equal(z.v,0);a.equal(z.final,0);a.equal(z.loss,z.initial)});
t('同电压无转移',()=>{let z=M.solve(1,2,7,7);a.equal(z.loss,0);a.equal(z.transfer,0)});
t('相邻电压',()=>{let z=M.solve(10,10,.1,.10000000000000002);a.ok(Math.abs(z.loss/1e-33-1)<1e-14);a.ok(z.transfer<0)});
t('电荷守恒',()=>{let z=M.solve(12,34,10,-3);a.ok(Math.abs(z.Q1f+z.Q2f-z.Q)<1e-10);a.ok(Math.abs(z.initial-z.final-z.loss)<1e-10)});
t('非法',()=>a.throws(()=>M.solve(0,1,1,2)));

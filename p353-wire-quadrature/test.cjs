const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('中点解析',()=>{let z=M.solve(2,0,1,1,100);a.ok(Math.abs(z.exact-1e-7*Math.sqrt(2))<1e-20)});
t('对称几何',()=>{let p=M.solve(1,2,.2,3,100),q=M.solve(1,-2,.2,3,100);a.ok(Math.abs(p.exact/q.exact-1)<1e-14);a.ok(Math.abs(p.mid/q.mid-1)<1e-14)});
t('反向与零电流',()=>{let p=M.solve(1,0,.2,-3,100);a.ok(p.exact<0&&p.mid<0&&p.trap<0);a.equal(M.solve(1,0,.2,0,100).exact,0)});
t('远场有限',()=>{let z=M.solve(.1,20,.01,5,10);a.ok(z.exact>0&&z.mid>0&&z.trap>0)});
t('平滑细化',()=>{let p=M.solve(1,.2,1,1,10),q=M.solve(1,.2,1,1,100);a.ok(q.midError<p.midError&&q.trapError<p.trapError)});
t('非法',()=>{a.throws(()=>M.solve(0,0,1,1,100));a.throws(()=>M.solve(1,0,0,1,100));a.throws(()=>M.solve(1,0,1,1,0))});

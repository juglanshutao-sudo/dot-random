const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('解析式',()=>{let z=M.run(1,.01,10,'Euler');a.equal(M.exact(z,.5*z.T),.25);a.equal(M.exact(z,z.T*2),0)});
t('不负液位',()=>{for(let m of ['Euler','Midpoint'])for(let N of [5,10,100]){let z=M.run(2,.005,N,m);a.ok(z.rows.every(x=>x.h>=0));a.ok(z.rows.every((x,i)=>!i||x.h<=z.rows[i-1].h));a.equal(z.rows.at(-1).h,0)}});
t('事件在步内',()=>{for(let m of ['Euler','Midpoint']){let z=M.run(1,.01,20,m);a.ok(z.event>0&&z.event<2*z.T);a.ok(z.event>=z.rows.at(-2).t&&z.event<=z.rows.at(-1).t)}});
t('Euler提前',()=>a.ok(M.run(1,.01,10,'Euler').event<M.run(1,.01,10,'Euler').T));
t('细化降低早期误差',()=>{for(let m of ['Euler','Midpoint'])a.ok(M.run(1,.01,100,m).maxError<M.run(1,.01,10,m).maxError)});
t('拒绝输入',()=>{a.throws(()=>M.run(0,.01,10,'Euler'));a.throws(()=>M.run(1,.2,10,'Euler'));a.throws(()=>M.run(1,.01,5.5,'Euler'))});

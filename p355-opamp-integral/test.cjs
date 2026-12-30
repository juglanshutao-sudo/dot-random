const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('初值',()=>a.equal(M.solve(1,1000,1,10,0,4,'sine',0).out,4));
t('正弦半周',()=>{let z=M.solve(1,1000,1,10,0,0,'sine',.5);a.ok(Math.abs(z.out+100/Math.PI)<1e-12)});
t('方波半周',()=>a.equal(M.solve(1,1000,1,10,0,0,'square',.5).out,-50));
t('完整周期返回初值',()=>{for(let w of ['sine','square'])a.equal(M.solve(1,1000,1,10,0,3,w,4).out,3)});
t('DC偏置',()=>a.equal(M.solve(1,1000,0,10,2,3,'square',1).out,-197));
t('非法',()=>{a.throws(()=>M.solve(0,1,1,1,0,0,'sine',0));a.throws(()=>M.solve(1,1,1,0,0,0,'sine',1))});
t('近整数周期稳定相位',()=>{let x=M.solve(1,1,100,1,0,0,'sine',.9999999999999999);a.ok(Math.abs(x.input/(-2*Math.PI*1e-14)-1)<1e-14);a.ok(Math.abs(x.area/(Math.PI*1e-30)-1)<1e-14);let y=M.solve(1,1,100,1,0,0,'square',.9999999999999999);a.ok(Math.abs(y.area/1e-14-1)<1e-14)});
t('近半周期稳定输入',()=>{for(let [p,v] of [[.5000000000000001,-1],[.4999999999999999,1]]){let z=M.solve(1,1,100,1,0,0,'sine',p);a.ok(Math.abs(z.input/(v*2*Math.PI*1e-14)-1)<1e-14)}});

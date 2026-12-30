const t=require('node:test'),a=require('node:assert/strict'),m=require('./core.js');
t('known fixed point, period two, boundary orbit',()=>{let z=m.run(2.8,.123,1e-7);a.equal(z.period,1);a.ok(Math.abs(z.x.at(-1)-(1-1/2.8))<1e-12);a.ok(Math.abs(z.lyap-Math.log(.8))<1e-12);let q=m.run(3.2,.123,1e-7);a.equal(q.period,2);let b=m.run(4,.5,1e-7);a.equal(b.x[1],1);a.equal(b.x[2],0);a.equal(b.period,1);a.ok(Math.abs(b.lyap-Math.log(4))<1e-12)})
t('known period window and sensitive trajectory',()=>{let q=m.run(3.83,.123,1e-7);a.equal(q.period,3);let z=m.run(3.9,.123,1e-7);a.ok(z.lyap>0);a.ok(z.first!==null);a.ok(z.x.every(v=>v>=0&&v<=1))})
t('invalid values rejected',()=>{for(let v of [[2.4,.1,1e-7],[4.01,.1,1e-7],[3,0,1e-7],[3,.9999,1e-3],[3,.5,0]])a.throws(()=>m.run(...v))})

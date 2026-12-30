const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js');
const near=(x,y,k=1e-12)=>a.ok(Math.abs(x-y)<k*Math.max(1,Math.abs(y)),x+' != '+y);
t('genuine complex sine and exponent',()=>{let z=m.evalComplex('sin',{r:.3,i:.2});near(z.r,Math.sin(.3)*Math.cosh(.2));near(z.i,Math.cos(.3)*Math.sinh(.2));z=m.evalComplex('exp',{r:1,i:.2});near(z.r,Math.E*Math.cos(.2));near(z.i,Math.E*Math.sin(.2))});
t('complex polynomial multiplication',()=>{let z=m.evalComplex('poly',{r:1,i:2});near(z.r,-12);near(z.i,-6)});
t('analytic complex derivative tiny step',()=>{for(let name of ['sin','exp','poly']){let d=m.run({name,x:1.2});near(d.rows.at(-1).cs,d.exact);a.equal(d.rows.at(-1).forward,0);a.equal(d.rows.at(-1).central,0)}});
t('order ratios before cancellation',()=>{let d=m.run({name:'exp',x:1});let [a0,b]=d.rows;near(a0.forwardError/b.forwardError,10,0.1);near(a0.centralError/b.centralError,100,.01);near(a0.csError/b.csError,100,.01)});
t('zero derivative handled absolute metric',()=>{let d=m.run({name:'poly',x:Math.sqrt(2/3)});a.ok(Number.isFinite(d.exact));a.ok(d.rows.every(x=>Number.isFinite(x.csError)))});
t('invalid and nonanalytic choice rejected',()=>{for(let p of [{name:'abs',x:1},{name:'sin',x:''},{name:'exp',x:4}])a.throws(()=>m.run(p))});

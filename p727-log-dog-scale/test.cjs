const a=require('assert'),{N,kernels,field,experiment,scales,ratios,shapes}=require('./core');
for(let s of scales){let {g,d}=kernels(s);a(Math.abs(g.reduce((x,y)=>x+y,0)-1)<1e-12);a(Math.abs(d.reduce((x,y)=>x+y,0))<1e-12)}
for(let s of scales)for(let k of ratios){let e=experiment('flat',s,k);a(Math.max(...e.log.map(Math.abs))<1e-12);a(Math.max(...e.dog.map(Math.abs))<1e-12);a(e.rmse<1e-12)}
let e=experiment('blob2',2,1.1);a(e.centerLog<0&&e.centerDog<0);a(Math.abs(e.centerLog+.5)<.01);let small=experiment('blob2',2,1.1),large=experiment('blob2',2,1.6);a(small.rmse<large.rmse);
for(let shape of shapes)for(let s of scales)for(let k of ratios){let e=experiment(shape,s,k);a(e.log.length===N*N&&e.dog.length===N*N);a([...e.log,...e.dog,e.rmse].every(Number.isFinite));a(e.rmse>=0)}console.log('DC test, blob analytic center check, near-scale comparison, all finite');

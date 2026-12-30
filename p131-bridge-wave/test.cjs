const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js'),p={Vp:12,f:50,R:100};
const near=(x,y,e=1e-9)=>a.ok(Math.abs(x-y)<e*Math.max(1,Math.abs(y)),x+' != '+y);
t('positive half conducts A→P,N→B',()=>{let d=m.solve(p),z=d.at(.25);near(z.vin,12);near(z.out,12);near(z.i,.12);a.deepEqual(z.path,['D1','D4'])});
t('negative half same load direction',()=>{let z=m.solve(p).at(.75);near(z.vin,-12);near(z.out,12);near(z.i,.12);a.deepEqual(z.path,['D2','D3'])});
t('zero crossing no load current',()=>{let d=m.solve(p);for(let x of [0,.5,1]){a.equal(d.at(x).i,0);a.deepEqual(d.at(x).path,[])}});
t('mean RMS power and doubled frequency',()=>{let d=m.solve(p);near(d.avg,24/Math.PI);near(d.rms,12/Math.sqrt(2));near(d.power,.72);near(d.fout,100);near(d.sampleAvg,d.avg,1e-5)});
t('zero input all no current',()=>{let d=m.solve({...p,Vp:0});a.equal(d.avg,0);a.ok(d.samples.every(x=>x.out===0&&x.path.length===0))});
t('invalid ranges',()=>{for(let x of [{Vp:-1},{f:0},{R:''},{R:0}])a.throws(()=>m.solve({...p,...x}));a.throws(()=>m.solve(p).at(1.1))});

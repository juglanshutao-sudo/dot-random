const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js');
const p={Vin:24,D:.5,L:100,f:100,R:12},near=(x,y)=>a.ok(Math.abs(x-y)<1e-9*Math.max(1,Math.abs(y)),x+' vs '+y);
t('ideal CCM hand calculation',()=>{let x=m.solve(p);near(x.Vout,12);near(x.avg,1);near(x.ripple,.6);near(x.min,.7);near(x.max,1.3);a.equal(x.mode,'CCM')});
t('volt second balance and endpoints',()=>{let x=m.solve(p);near(x.vOn*x.ton+x.vOff*x.toff,0);near(x.at(0).i,x.min);near(x.at(.5).i,x.max);near(x.at(1).i,x.min)});
t('BCM exact critical and disabled DCM',()=>{let x=m.solve({...p,R:40});a.equal(x.mode,'BCM');near(x.min,0);x=m.solve({...p,R:41});a.equal(x.mode,'DCM');a.equal(x.at(.4).i,null);a.equal(x.at(.4).vL,null)});
t('balance multiple duties',()=>{for(let D of [.05,.3,.9]){let x=m.solve({...p,D,R:1});near(x.Vout,p.Vin*D);near(x.vOn*x.ton+x.vOff*x.toff,0);near(x.at(D).i,x.max)}});
t('waveform square state',()=>{let x=m.solve(p);a.equal(x.at(.1).sw,24);a.equal(x.at(.6).sw,0);a.equal(x.at(1).sw,24)});
t('invalid parameters and out-of-range phase',()=>{for(let patch of [{D:0},{D:1},{L:0},{R:0},{f:''},{Vin:-1}])a.throws(()=>m.solve({...p,...patch}));a.throws(()=>m.solve(p).at(2))});

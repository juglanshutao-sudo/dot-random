const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js');
const near=(x,y)=>a.ok(Math.abs(x-y)<1e-9*Math.max(1,Math.abs(y)),x+' != '+y);
t('single fixed pulley only changes direction',()=>{let d=m.solve({mode:'fixed',W:400,pull:2});a.equal(d.n,1);near(d.force,400);near(d.lift,2)});
t('movable with redirect two supports',()=>{let d=m.solve({mode:'two',W:400,pull:2});near(d.force,200);near(d.lift,1);a.equal(d.n,2);near(d.support,400)});
t('two moving sheaves four supports',()=>{let d=m.solve({mode:'four',W:400,pull:2});near(d.force,100);near(d.lift,.5);a.equal(d.n,4)});
t('rope length and work invariant',()=>{for(let mode of ['fixed','two','four']){let d=m.solve({mode,W:210,pull:1.234});near(d.n*d.lift,d.p.pull);near(d.workIn,d.workOut);near(d.netForce,0)}});
t('zero pull and weight valid',()=>{let d=m.solve({mode:'four',W:0,pull:0});a.equal(d.force,0);a.equal(d.workIn,0);a.equal(d.lift,0)});
t('invalid mode/number',()=>{for(let p of [{mode:'six',W:100,pull:1},{mode:'two',W:'',pull:1},{mode:'fixed',W:10,pull:-1}])a.throws(()=>m.solve(p))});

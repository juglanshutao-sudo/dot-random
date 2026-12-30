const t=require('node:test'),a=require('node:assert/strict'),m=require('./model.js'),p={mode:'isoT',n:1,T1:300,V1:10,V2:20,T2:450,gamma:1.4};
const near=(x,y,k=1e-9)=>a.ok(Math.abs(x-y)<k*Math.max(1,Math.abs(y)),x+' != '+y);
t('isothermal expansion hand work',()=>{let d=m.solve(p);near(d.W,8.314462618*300*Math.log(2));near(d.U,0);near(d.Q,d.W);near(d.end.T,300)});
t('isobaric expansion constant P',()=>{let d=m.solve({...p,mode:'isoP'});near(d.W,8.314462618*300);near(d.end.P,d.start.P);near(d.end.T,600);near(d.Q,d.U+d.W)});
t('isochoric work zero and T target',()=>{let d=m.solve({...p,mode:'isoV'});near(d.W,0);near(d.end.V,10);near(d.end.T,450);near(d.Q,d.U)});
t('adiabatic compression and expansion',()=>{for(let V2 of [5,20]){let d=m.solve({...p,mode:'adia',V2});near(d.Q,0);near(d.W,-d.U);near(d.end.P*d.end.V**p.gamma,d.start.P*d.start.V**p.gamma);a.equal(Math.sign(d.W),Math.sign(V2-p.V1))}});
t('numeric integral agrees and first law holds',()=>{for(let mode of ['isoT','isoP','isoV','adia']){let d=m.solve({...p,mode});near(d.integral,d.W,1e-5);near(d.Q-d.W,d.U);for(let x of d.path)near(x.P*x.V,p.n*8.314462618*x.T)}});
t('zero change and invalid',()=>{let d=m.solve({...p,V2:10});near(d.W,0);for(let q of [{V1:0},{gamma:1},{n:''},{mode:'x'}])a.throws(()=>m.solve({...p,...q}))});

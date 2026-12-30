const test=require('node:test'),a=require('node:assert/strict'),m=require('./model.js');
const p={R:2,L:.1,J:.02,b:.01,K:.1,V:12,T:.05,duration:2};const near=(v,w,tol=1e-7)=>a.ok(Math.abs(v-w)<=tol*Math.max(1,Math.abs(w)),v+' != '+w);
test('initial and steady statics',()=>{let d=m.solve(p);near(d.at(0).i,0);near(d.at(0).w,0);near(d.iInf,(p.b*p.V+p.K*p.T)/(p.R*p.b+p.K**2));near(d.wInf,(p.K*p.V-p.R*p.T)/(p.R*p.b+p.K**2))});
test('decoupled exact exponentials',()=>{let d=m.solve({...p,K:0});let x=d.at(.2);near(x.i,p.V/p.R*(1-Math.exp(-p.R*.2/p.L)));near(x.w,-p.T/p.b*(1-Math.exp(-p.b*.2/p.J)))});
test('closed form compares independent RK4 under and overdamped cases',()=>{for(const p0 of [p,{...p,R:.1,L:1,J:1,b:.1,K:3},{...p,K:0,R:1,L:1,J:1,b:1}]){const d=m.solve(p0),rhs=([i,w])=>[(p0.V-p0.R*i-p0.K*w)/p0.L,(p0.K*i-p0.b*w-p0.T)/p0.J],add=(v,k,h)=>v.map((x,j)=>x+h*k[j]);let x=[0,0],dt=.0001;for(let n=0;n<2300;n++){const k1=rhs(x),k2=rhs(add(x,k1,dt/2)),k3=rhs(add(x,k2,dt/2)),k4=rhs(add(x,k3,dt));x=x.map((v,j)=>v+dt*(k1[j]+2*k2[j]+2*k3[j]+k4[j])/6);}near(d.at(.23).i,x[0]);near(d.at(.23).w,x[1])}});
test('power balance and signed load',()=>{const d=m.solve({...p,V:-12,T:0});const x=d.at(.6);a.ok(x.w<0);near(x.balance,0);a.ok(x.loss>=0)});
test('zero source and load',()=>{let d=m.solve({...p,V:0,T:0});a.equal(d.at(.4).w,0);a.equal(d.at(.4).i,0)});
test('parameter errors',()=>{for(const patch of [{R:0},{L:''},{J:0},{b:-1},{K:-2},{duration:0}])a.throws(()=>m.solve({...p,...patch}));a.throws(()=>m.solve({...p,b:0,K:0}))});

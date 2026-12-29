// Independent model oracles; run with node --test. No author implementation edits.
const A=require('node:assert/strict'),test=require('node:test'),path=require('node:path');
const root=process.env.BATCH_ROOT||path.resolve(__dirname,'../../../..');
const requireModel=(d)=>require(path.join(root,d,'model.js'));
const close=(a,b,tol=1e-9)=>A(Math.abs(a-b)<=tol*Math.max(1,Math.abs(b)),`${a} != ${b} (tol=${tol})`);
test('P17 independent multi-segment analytic charge-energy oracle and sample KVL',()=>{
 const M=requireModel('p17-rc-transient');
 const R=47,Cmicro=220,C=Cmicro*1e-6,init=-4,steps=[{ms:5,v:7},{ms:13,v:-2},{ms:17,v:0},{ms:42,v:5}];
 const m=M.create(R,Cmicro,init,steps);let previous=init,elapsed=0,totalE=0,totalQ=0;
 for (const [k,s] of steps.entries()){
  const dt=s.ms/1000,vf=s.v+(previous-s.v)*Math.exp(-dt/(R*C));
  const Es=s.v*C*(vf-previous), dCap=C/2*(vf*vf-previous*previous);
  totalE+=Es;totalQ+=Es-dCap;
  close(m.segments[k].initial,previous);close(m.segments[k].final,vf);close(m.segments[k].energySource,Es);close(m.segments[k].heat,Es-dCap);
  elapsed+=dt;
  const lhs=M.evaluate(m,elapsed,'left'),rhs=M.evaluate(m,elapsed,'right');close(lhs.vc,rhs.vc);close(lhs.vs,lhs.vc+lhs.vr);close(rhs.vs,rhs.vc+rhs.vr);
  if(k<steps.length-1){close(lhs.vs,s.v);close(rhs.vs,steps[k+1].v);close(rhs.i,(steps[k+1].v-vf)/R);}
  previous=vf;
 }
 close(m.final,previous);close(m.energySource,totalE);close(m.heat,totalQ);close(m.residual,0);
 for(const point of M.sample(m,31)){A(Object.values(point).every(Number.isFinite));close(point.vs,point.vc+point.i*R);}
});
test('P17 independent parse and extreme range rejection, zero and slow charge',()=>{
 const M=requireModel('p17-rc-transient');
 for(const csv of ['duration_ms,voltage_v\n0,2','duration_ms,voltage_v\n1000,-101','duration_ms,voltage_v\n1e309,3','duration_ms,voltage_v\n10,'])A.throws(()=>M.parse(csv));
 const m=M.create(1e9,1e6,0,[{ms:.001,v:100}]);
 A(m.final>=0&&m.heat>0);A(Number.isFinite(m.heat));
 A.throws(()=>M.create(1,1,0,[]));
 A.throws(()=>M.evaluate(m,m.time+1));
});
test('P18 covariance via independent double sum and mixture analytic acceptance scenarios',()=>{
 const M=requireModel('p18-tolerance-stack');
 const parts=[{name:'A',sign:1,nominal:3,tol:.7,orientation:1},{name:'B',sign:-1,nominal:7,tol:.2,orientation:-1},{name:'C',sign:1,nominal:6,tol:1.1,orientation:-1}];
 for(const rho of [0,.2,.6,1]){
  let c=0,v=0;
  for(let i=0;i<parts.length;i++){
   const x=parts[i];c+=x.sign*x.nominal;
   for(let j=0;j<parts.length;j++){const y=parts[j];v+=x.sign*y.sign*x.tol*y.tol*(i===j?1:rho*x.orientation*y.orientation)/3;}
  }
  const th=M.theoretical(parts,rho);close(th.center,c);close(th.covarianceSD,Math.sqrt(v));
  const sim=M.simulate(parts,rho,20261230,30000,c-1,c+1);
  A(Math.abs(sim.mean-c)<.025);A(Math.abs(sim.sd-Math.sqrt(v))<.025);A(sim.min>=c-th.worst-1e-12&&sim.max<=c+th.worst+1e-12);
 }
 const pair=[{name:'X',sign:1,nominal:10,tol:1,orientation:1},{name:'Y',sign:1,nominal:10,tol:1,orientation:1}];
 // Independent sum of two uniform[-1,1] has triangular distribution, acceptance
 // |x|<=0.5 = 7/16. Common equal factor has |2U|<=0.5 probability 1/4.
 for(const [rho,flip,oracle] of [[0,1,.4375],[1,1,.25],[.5,1,.34375],[1,-1,1],[.5,-1,.71875]]){
  const q=pair.map((p,i)=>({...p,orientation:i?flip:1})),r=M.simulate(q,rho,31,40000,19.5,20.5);
  A(Math.abs(r.passRate-oracle)<.015,`${rho}/${flip}: ${r.passRate} != ${oracle}`);
 }
});
test('P18 deterministic decimal equality, zero tolerance and inclusive limits',()=>{
 const M=requireModel('p18-tolerance-stack');
 const parts=[{name:'A',sign:1,nominal:.1,tol:0,orientation:1},{name:'B',sign:1,nominal:.2,tol:0,orientation:-1}];
 const r=M.simulate(parts,.5,3,300,.3,.3);
 A.equal(r.pass,300,'0.1+0.2 nominal equality must not fail every sample at inclusive 0.3');
 close(r.sd,0);
});
test('P18 deterministic seed, percentiles and worst-case support',()=>{
 const M=requireModel('p18-tolerance-stack');
 const p=[{name:'x',sign:-1,nominal:17,tol:.5,orientation:1},{name:'y',sign:1,nominal:32,tol:1,orientation:-1}];
 const x=M.simulate(p,.53,0,500,13.5,16.5),y=M.simulate(p,.53,0,500,13.5,16.5);
 A.deepEqual(x,y);A.equal(x.pass,x.n); A(x.q025<=x.median&&x.median<=x.q975);
 A.throws(()=>M.simulate(p,.5,-1,100,14,16));A.throws(()=>M.theoretical(p,1.1));
});
test('P19 exact independent integer oracle on 33 seeded search configurations',()=>{
 const M=requireModel('p19-gear-ratio');let seed=991;
 const rnd=(lo,hi)=>{seed=(Math.imul(1664525,seed)+1013904223)>>>0;return lo+seed%(hi-lo+1)};
 for(let k=0;k<33;k++){
  let n=rnd(17,22),max=n+rnd(3,8),a=rnd(2,8),b=[2,4,5,8,10][rnd(0,4)],pct=rnd(1,25),mod=rnd(1,5),low=rnd(12,45),high=low+rnd(5,60);
  const target=a/b,q={target,module:mod,minTeeth:n,maxTeeth:max,minCenter:low,maxCenter:high,maxError:pct,inputRPM:1440};
  let centers=[],qual=[];
  for(let z1=n;z1<=max;z1++)for(let z2=n;z2<=max;z2++){
   const cent2=mod*(z1+z2);if(cent2<2*low||cent2>2*high)continue;
   centers.push([z1,z2]);if(100*Math.abs(z2*b-z1*a)<=pct*z1*a)qual.push([z1,z2]);
  }
  const r=M.solve(q);A.equal(r.centerCount,centers.length);
  A.deepEqual(r.all.map(x=>x.z1+','+x.z2).sort(),qual.map(x=>x.join(',')).sort());
  for(const x of r.all){close(x.outRPM,1440*x.z1/x.z2);close(x.center,mod*(x.z1+x.z2)/2);}
  if(centers.length){const oracle=Math.min(...centers.map(([z1,z2])=>100*Math.abs(z2*b-z1*a)/(z1*a)));close(r.closest.error,oracle);}
 }
});
test('P19 exact geometric boundary, empty feasible centers, invalid teeth',()=>{
 const M=requireModel('p19-gear-ratio'),q={target:1.5,module:2,minTeeth:20,maxTeeth:30,minCenter:50,maxCenter:50,maxError:0,inputRPM:1500};
 A.deepEqual(M.solve(q).all.map(x=>[x.z1,x.z2]),[[20,30]]);
 A.equal(M.solve({...q,minCenter:200,maxCenter:201}).closest,null);
 A.throws(()=>M.solve({...q,maxTeeth:20.5}));
});
test('P20 independent planar IK/FK cross-check across 60 diverse configurations',()=>{
 const M=requireModel('p20-arm-workspace');
 const ca=d=>Math.cos(d*Math.PI/180),sa=d=>Math.sin(d*Math.PI/180);
 for(const [a,b] of [[37,52],[81,31],[130,130]])for(const q1 of [-153,-44,17,111])for(const q2 of [-149,-78,-33,39,126]){
  const x=a*ca(q1)+b*ca(q1+q2),y=a*sa(q1)+b*sa(q1+q2);
  const r=M.ik(a,b,x,y);A.equal(r.solutions.length,2);
  for(const s of r.solutions){
   close(a*ca(s.q1)+b*ca(s.q1+s.q2),x,1e-7);
   close(a*sa(s.q1)+b*sa(s.q1+s.q2),y,1e-7);
   close(s.det,a*b*sa(s.q2),1e-7);
  }
  A(r.solutions[0].q2*r.solutions[1].q2<0);
 }
});
test('P20 exact reachable and infeasible annulus, folded infinity and singular',()=>{
 const M=requireModel('p20-arm-workspace');
 A.equal(M.ik(100,20,80,0).kind,'singular');A.equal(M.ik(100,20,120,0).kind,'singular');
 A.equal(M.ik(100,20,79.99,0).kind,'unreachable'); A.equal(M.ik(100,20,120.01,0).kind,'unreachable');
 A.equal(M.ik(100,100,0,0).kind,'infinite');
 const p=M.ik(100,100,.0003,-.0002);A.equal(p.solutions.length,2);
 for(const s of p.solutions)A(Math.hypot(s.tip[0]-.0003,s.tip[1]+.0002)<1e-7);
});

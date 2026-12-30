const test=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
const p={area:1,f:.5,La:.1,Lb:.1,ka:.1,kb:.1,hh:10,hc:10,Th:30,Tc:18},near=(x,y,t=1e-9)=>a.ok(Math.abs(x-y)<t,`${x} vs ${y}`);
test('same materials: 1.2 K/W and 10 W',()=>{let r=M.solve(p);near(r.totalR,1.2);near(r.Q,10);near(r.T1,29);near(r.T2,19);near(r.Qa,5);near(r.Qb,5);near(r.residual,0);near(r.baseQ,r.Q)});
test('parallel path conductance and distinct heat share',()=>{let r=M.solve({...p,f:.9,kb:1});near(r.coreG,1.9);near(r.Q,12/(.2+1/1.9));near(r.Qa/r.Q,.9/1.9);near(r.Qb/r.Q,1/1.9);a.ok(r.Q>r.baseQ)});
test('zero area branch is open not zero resistance',()=>{let r=M.solve({...p,f:0,kb:1});a.equal(r.Ra,null);near(r.Qa,0);near(r.Q,40);a.equal(M.solve({...p,f:1}).Rb,null)});
test('reverse heat flow and equal temperature',()=>{let r=M.solve({...p,Th:18,Tc:30});near(r.Q,-10);near(r.T1,19);near(r.T2,29);near(r.Qa,-5);let q=M.solve({...p,Th:20,Tc:20});near(q.Q,0);a.equal(q.shareB,null)});
test('reject invalid inputs including blank and zero physical parameters',()=>{for(let bad of [{area:0},{ka:0},{Lb:-1},{hh:0},{f:1.1},{Tc:''},{Th:NaN}])a.throws(()=>M.solve({...p,...bad}))});

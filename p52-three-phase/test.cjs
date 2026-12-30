const test=require('node:test'),a=require('node:assert/strict'),M=require('./model.js'),near=(x,y,t=1e-8)=>a.ok(Math.abs(x-y)<t,`${x} vs ${y}`);
const p={Vll:300,R:30,X:0,mode:'Y',f:50};
test('Y resistance and line-phase magnitudes',()=>{let r=M.solve(p);near(r.phaseV,300/Math.sqrt(3));near(r.phaseI,10/Math.sqrt(3));near(r.lineI,r.phaseI);near(r.P,3000);near(r.Q,0);near(r.S,3000);near(r.lineIPh[0].angle,0);near(r.kcl,0);near(r.analyticResidual,0)});
test('delta line/phase and 30 degree reference',()=>{let r=M.solve({...p,mode:'D'});near(r.phaseV,300);near(r.phaseI,10);near(r.lineI,10*Math.sqrt(3));near(r.phaseVPh[0].angle,30);near(r.phaseIPh[0].angle,30);near(r.lineIPh[0].angle,0);near(r.P,9000);near(r.kcl,0)});
test('inductive and capacitive signs, phase and power',()=>{let a=M.solve({...p,X:40}),b=M.solve({...p,X:-40});near(a.pf,.6);near(a.Q,1440);near(a.P,1080);near(a.S,1800);near(a.lineIPh[0].angle,-Math.atan2(40,30)*180/Math.PI);near(b.Q,-a.Q);near(b.lineIPh[0].angle,-a.lineIPh[0].angle)});
test('pure reactive balanced, delta 3x Y with same line voltage and Z',()=>{let a=M.solve({...p,R:0,X:20}),b=M.solve({...p,R:0,X:20,mode:'D'});near(a.P,0);near(a.pf,0);near(b.lineI/a.lineI,3);near(b.Q/a.Q,3);near(b.S/a.S,3)});
test('zero voltage yields zero powers and undefined zero angle',()=>{let r=M.solve({...p,Vll:0});near(r.S,0);a.equal(r.lineIPh[0].angle,null);a.equal(r.phaseVPh[0].angle,null);near(r.pf,1)});
test('sum instantaneous three-phase load power constant',()=>{for(let mode of ['Y','D']){let r=M.solve({...p,mode,X:40});a.ok(r.wave.every(z=>Math.abs(z.total-r.P)<1e-8));near(r.wave[0].phase.length,3)}});
test('invalid impedance, type and blanks reject',()=>{for(let q of [{R:0,X:0},{R:-1},{Vll:''},{f:0},{mode:'Z'}])a.throws(()=>M.solve({...p,...q}))});

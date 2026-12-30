const test=require('node:test'),a=require('node:assert/strict'),M=require('./model.js'),near=(x,y,t=1e-8)=>a.ok(Math.abs(x-y)<t,`${x} vs ${y}`);
const p={R:10,Lm:10,Cu:100,V:10};
test('resonance: pure resistance and unity resistor gain',()=>{let c=M.constants(p),r=M.at(p,c.f0);near(r.X,0);near(r.Z,10);near(r.I,1);near(r.gR,1);near(r.phaseI,0);near(r.P,10);near(r.Qvar,0);near(r.VL,r.VC);near(r.gL,c.Q)});
test('half power roots both equal 1/sqrt2 gain and bandwidth R/L',()=>{let c=M.constants(p);near(c.f2-c.f1,p.R/(2*Math.PI*.01));for(let f of [c.f1,c.f2])near(M.at(p,f).gR,1/Math.sqrt(2));near(c.f1*c.f2,c.f0*c.f0,1e-6)});
test('phase sign and component gains',()=>{let c=M.constants(p),lo=M.at(p,c.f0/10),hi=M.at(p,c.f0*10);a.ok(lo.phaseI>0);a.ok(hi.phaseI<0);near(lo.phaseL-lo.phaseI,90);near(hi.phaseC-hi.phaseI,-90);near(Math.hypot(lo.VR,lo.VL-lo.VC),10)});
test('zero source, transfer still defined and all power zero',()=>{let c=M.constants({...p,V:0}),r=M.at({...p,V:0},c.f1);near(r.I,0);near(r.P,0);near(r.gR,1/Math.sqrt(2));near(r.pf,1/Math.sqrt(2))});
test('critical and overdamped classification',()=>{let r=M.constants({...p,R:20});near(r.zeta,1);near(r.fd,0);a.equal(r.classification,'critical');a.equal(M.constants({...p,R:40}).fd,null)});
test('narrow high-Q and broad low-Q sweep includes exact special points',()=>{for(let R of [.01,1e5]){let q={...p,R},c=M.constants(q),s=M.sweep(q,c.f0*2);a.ok(s.some(r=>r.f===c.f0));a.ok(s.some(r=>r.f===c.f1));a.ok(s.some(r=>r.f===c.f2));a.ok(s.every(r=>Object.values(r).every(Number.isFinite)));a.ok(s.every((r,i)=>i===0||r.f>s[i-1].f))}});
test('invalid and blanks reject',()=>{for(let q of [{R:0},{Lm:0},{Cu:''},{V:-1}])a.throws(()=>M.constants({...p,...q}));a.throws(()=>M.at(p,0))});

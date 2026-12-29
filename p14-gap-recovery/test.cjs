const a=require('node:assert/strict');const m=require('./model.js');
let x=m.recover(m.parseSeries('t,value\n0,0\n1,\n2,4\n4,8\n5,'));
a.equal(x[1].linear,2);a.equal(x[1].nearest,0);a.ok(Math.abs(x[1].local-2)<1e-10);a.equal(x[4].linear,null);
a.throws(()=>m.parseSeries('t,value\n1,3\n1,4\n2,'));
a.throws(()=>m.parseSeries('t,value\n0,0\n1,NaN\n2,3'));
const first=m.generate(27,.2,12,'smooth');a.deepEqual(first,m.generate(27,.2,12,'smooth'));a.equal(first.filter(x=>x.v===null).length,12);
let e=m.experiment(27,40);a.equal(e.length,18);a.ok(e.every(r=>Object.values(r.wins).reduce((s,x)=>s+x,0)===40));a.ok(e.every(r=>[r.nearest,r.linear,r.local].every(Number.isFinite)));
console.log(JSON.stringify({tests:'line exact/local/nearest tie, no extrapolation, duplicate/NaN rejection, seed and matrix validation',experiments:e},null,2));

// Independent review counterexample: finite observations can overflow derived arithmetic.
a.throws(()=>m.recover(m.parseSeries('t,value\n0,1e308\n1,\n2,-1e308')), /范围|非有限/);
console.log('review regression PASS: unsafe magnitude rejected');

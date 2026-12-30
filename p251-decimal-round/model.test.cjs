const test=require('node:test'),a=require('node:assert/strict'),R=require('./model.js');
test('ties',()=>{a.equal(R.compare('-2.5',0,'away').exact,'-3');a.equal(R.compare('-2.5',0,'positive').exact,'-2');a.equal(R.compare('2.5',0,'even').exact,'2');a.equal(R.compare('3.5',0,'even').exact,'4')});
test('directions',()=>{a.equal(R.compare('-1.01',1,'floor').exact,'-1.1');a.equal(R.compare('-1.01',1,'ceil').exact,'-1.0')});
test('counterexample',()=>{let r=R.compare('1.005',2,'away');a.equal(r.exact,'1.01');a.equal(r.approx,'1.00');a.ok(r.different)});
test('large and zero',()=>{a.equal(R.compare('9007199254740993',0,'away').approx,'9007199254740992');a.equal(R.compare('-0.001',2,'even').exact,'0.00')});
test('invalid',()=>{for(let s of ['1e2','1.','NaN',''])a.throws(()=>R.compare(s,2,'even'));a.throws(()=>R.compare('1',11,'even'))});

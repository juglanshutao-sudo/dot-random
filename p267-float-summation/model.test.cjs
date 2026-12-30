const test=require('node:test'),a=require('node:assert/strict'),S=require('./model.js');
test('counterexample',()=>{let r=S.compare(['1e16','1','-1e16']);a.equal(r.binary.n,'1');a.equal(r.naive.value,0);a.equal(r.kahan.value,0);a.equal(r.naive.error.n,'-1')});
test('Kahan improves',()=>{let r=S.compare(['1e16','1','1','-1e16']);a.equal(r.kahan.value,2);a.equal(r.naive.value,0)});
test('decimal vs binary',()=>{let r=S.compare(['0.1','0.2']);a.deepEqual(r.decimal,{n:'3',d:'10'});a.notDeepEqual(r.binary,r.decimal)});
test('count',()=>{let r=S.compare(['1','2','3']);a.equal(r.naive.ops,3);a.equal(r.kahan.ops,12);a.equal(r.pairwise.ops,2);a.equal(r.pairwise.error.n,'0')});
test('invalid',()=>{for(let x of [['NaN'],['1e101'],[''],[],Array(2049).fill('1')])a.throws(()=>S.compare(x))});

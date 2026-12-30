const test=require('node:test'),a=require('node:assert/strict'),W=require('./model.js');
test('year cross',()=>{a.equal(W.forward('2021-01-01').iso,'2020-W53-5');a.equal(W.forward('2018-12-31').iso,'2019-W01-1')});
test('week 53',()=>{a.equal(W.back('2020-W53-7').date,'2021-01-03');a.throws(()=>W.back('2021-W53-1'))});
test('leap dates',()=>{a.equal(W.forward('2000-02-29').iso,'2000-W09-2');a.throws(()=>W.forward('1900-02-29'));a.throws(()=>W.forward('2027-02-29'))});
test('roundtrip',()=>{for(let y=1900;y<=2100;y++)for(let m of ['01-01','01-04','12-28','12-31']){let s=y+'-'+m;a.equal(W.back(W.forward(s).iso).date,s)}});
test('invalid',()=>{for(let s of ['2027-13-01','2027-1-01','1899-12-31'])a.throws(()=>W.forward(s));for(let s of ['2027-W00-1','2027-W01-0','2027-W1-1','2027-W01-8'])a.throws(()=>W.back(s))});

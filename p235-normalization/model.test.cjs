const test=require('node:test'),a=require('node:assert/strict'),N=require('./model.js');
test('canonical',()=>{let r=N.audit(['é','e\u0301'],'é');a.deepEqual(r.unique,{exact:2,NFC:1,NFD:1,NFKC:1});a.equal(r.matches.NFC.length,2)});
test('compat not canonical',()=>{let r=N.audit(['①','1'],'1');a.equal(r.unique.NFC,2);a.equal(r.unique.NFKC,1)});
test('canonical mark reorder',()=>a.equal(N.audit(['q\u0307\u0323','q\u0323\u0307'],'').unique.NFC,1));
test('case and spaces preserved',()=>a.equal(N.audit(['A','a',' A','A '],'A').unique.NFC,4));
test('wellformed and bounds',()=>{a.throws(()=>N.audit(['\ud800'],'x'));a.throws(()=>N.audit(Array(201).fill('x'),'x'));a.equal(N.audit([],'').unique.exact,0)});

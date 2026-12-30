const test=require('node:test'),a=require('node:assert/strict'),G=require('./model.js');
test('combining',()=>{let x=G.scan('e\u0301');a.deepEqual([x.units,x.points,x.count],[2,2,1])});
test('flag',()=>{let x=G.scan('🇨🇳');a.deepEqual([x.units,x.points,x.count],[4,2,1])});
test('family',()=>a.deepEqual([G.scan('👨‍👩‍👧‍👦').units,G.scan('👨‍👩‍👧‍👦').points,G.scan('👨‍👩‍👧‍👦').count],[11,7,1]));
test('CRLF',()=>{let r=G.scan('汉\r\n字');a.deepEqual(r.rows.map(x=>[x.index,x.units]),[[0,1],[1,2],[3,1]])});
test('empty limit surrogate',()=>{a.equal(G.scan('').count,0);a.throws(()=>G.scan('x'.repeat(20001)));a.equal(G.scan('\ud800').unpaired,1)});

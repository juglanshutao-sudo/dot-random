const test=require('node:test'),a=require('node:assert/strict'),G=require('./model.js');
test('capacity and collapsed gaps',()=>{let r=G.calc(500,100,10,2);a.equal(r.n,4);a.equal(r.fill.width,117.5);a.equal(r.fit.width,245);});
test('rows and no items',()=>{a.equal(G.calc(500,100,10,8).fit.active,4);a.equal(G.calc(500,100,10,0).fit.active,0)});
test('overflow minimum',()=>a.equal(G.calc(40,100,10,1).fit.width,100));
test('exact threshold',()=>a.equal(G.calc(320,100,10,3).n,3));
test('bad bounds',()=>{for(let x of [NaN,-1,1.5])a.throws(()=>G.calc(x,100,10,3))});

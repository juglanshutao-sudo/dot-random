const test=require('node:test'),a=require('node:assert/strict'),F=require('./model.js');
const rows=(b,g,s)=>b.map((x,i)=>({basis:x,grow:g[i],shrink:s[i]}));
test('grow',()=>a.deepEqual(F.solve(500,rows([100,100],[1,2],[1,1])).sizes,[200,300]));
test('partial grow',()=>a.deepEqual(F.solve(400,rows([100,100],[.2,.3],[1,1])).sizes,[140,160]));
test('weighted shrink',()=>a.deepEqual(F.solve(150,rows([100,200],[1,1],[1,1])).sizes,[50,100]));
test('partial shrink and zero',()=>{a.deepEqual(F.solve(100,rows([100,100],[1,1],[.2,.3])).sizes,[80,70]);a.equal(F.solve(100,rows([100,100],[0,0],[0,0])).remaining,-100)});
test('limits',()=>{a.throws(()=>F.solve(10,rows([10,100],[1,1],[100,1])));a.throws(()=>F.solve(0,rows([100,100],[1,1],[1,1])))});

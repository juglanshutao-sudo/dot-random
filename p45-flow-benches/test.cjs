const test=require('node:test'),assert=require('node:assert/strict');
const M=require('./model.js');
test('simple and antiparallel edges, certificate',()=>{
const e=[[0,1,3],[0,2,2],[1,2,1],[2,1,1],[1,3,2],[2,3,3]];
for(const a of ['ek','dinic']){let r=M.solve(4,e,a);assert.equal(r.value,5);assert.equal(r.cut,5);assert.equal(r.valid,true);}
});
test('disconnected and zero',()=>{for(const a of ['ek','dinic']){let r=M.solve(3,[[0,1,0]],a);assert.equal(r.value,0);assert(r.valid)}});
test('100 random small graphs versus exhaustive minimum cut',()=>{for(let s=1;s<=100;s++){let e=M.graph(7,.35,s),best=M.bruteCut(7,e);for(const a of ['ek','dinic']){let r=M.solve(7,e,a);assert.equal(r.value,best);assert(r.valid);}}});
test('invalid values fail reject, never implicitly parse empty',()=>{assert.throws(()=>M.parse(4,'0 1 '));assert.throws(()=>M.parse(4,'0 5 10'));assert.throws(()=>M.parse(4,'0 1 -2'));assert.throws(()=>M.parse(4,'0 1 1\n0 1 2'));});

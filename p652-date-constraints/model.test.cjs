const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('date',()=>{a.equal(m.ms('2024-02-29'),Date.UTC(2024,1,29));a.equal(m.ms('2023-02-29'),null);a.equal(m.ms('1969-12-31'),-86400000);a.equal(m.pred('2024-02-28',1).stepMismatch,true);a.equal(m.pred('bad',1).valueMissing,true);a.equal(m.pred('2026-01-08',2).stepMismatch,false)});
test('domain',()=>a.throws(()=>m.pred('',7)));

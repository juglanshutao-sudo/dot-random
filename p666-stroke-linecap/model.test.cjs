const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('caps',()=>{a.deepEqual(m.pred(40,8,'butt'),{bbox:[60,26,100,34],area:320});a.deepEqual(m.pred(0,8,'butt'),{bbox:null,area:0});a.deepEqual(m.pred(0,8,'square'),{bbox:[56,26,64,34],area:64});a.ok(Math.abs(m.pred(0,8,'round').area-16*Math.PI)<1e-6)});
test('domain',()=>a.throws(()=>m.pred(10,8,'butt')));

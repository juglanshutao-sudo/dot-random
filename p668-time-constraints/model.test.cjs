const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('time',()=>{a.equal(m.ms('24:00'),null);a.equal(m.ms('12:00:00.500'),43200500);a.equal(m.ms('00:15'),900000);a.equal(m.pred('00:15',1).valid,true);a.equal(m.pred('12:00',1).rangeUnderflow,true);a.equal(m.pred('12:00',1).rangeOverflow,true);a.equal(m.pred('12:00:15',3).valid,true)});
test('domain',()=>a.throws(()=>m.pred('',7)));

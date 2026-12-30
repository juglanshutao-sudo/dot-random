const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('align',()=>{a.equal(m.pred(5,'start',20,10,0),130);a.equal(m.pred(5,'end',20,10,0),70);a.equal(m.pred(5,'center',20,10,0),100);a.equal(m.pred(5,'nearest',20,10,120),120);a.equal(m.pred(1,'start',20,10,0),0);a.equal(m.pred(10,'end',20,10,0),240)});
test('domain',()=>a.throws(()=>m.pred(11,'start',20,10,0)));

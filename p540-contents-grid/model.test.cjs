const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('geometry',()=>{a.deepEqual(m.pred(3,8,300,true).map(x=>x.slice(0,2)),[[0,0],[102.66666666666667,0],[205.33333333333334,0],[0,48],[102.66666666666667,48]]);a.deepEqual(m.pred(2,0,200,false).map(x=>x.slice(0,2)),[[0,0],[100,0],[100,16],[100,32],[0,40]])});
test('domain',()=>{a.throws(()=>m.pred(0,0,200,true));a.throws(()=>m.pred(2,99,200,true));a.throws(()=>m.pred(2,0,12,true))});

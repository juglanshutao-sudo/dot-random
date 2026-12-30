const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('states',()=>{a.equal(m.classify([true,false,true]),2);a.throws(()=>m.classify([true,'false']))});
test('bounded',()=>{let x=[];for(let i=0;i<20;i++)x=m.append(x,'A1',i%2?'open':'closed');a.equal(x.length,16);a.equal(m.append(x,'bad','open'),x);a.equal(m.append(x,'A1','bad'),x)});

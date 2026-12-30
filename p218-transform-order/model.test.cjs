const test=require('node:test'),a=require('node:assert/strict'),T=require('./model.js');
const close=(x,y)=>x.forEach((v,i)=>a.ok(Math.abs(v-y[i])<1e-9));
test('TRS',()=>close(T.point(T.solve('TRS',10,0,90,2,2,0,0),1,0),[10,2]));
test('SRT',()=>close(T.point(T.solve('SRT',10,0,90,2,2,0,0),1,0),[0,22]));
test('origin',()=>close(T.point(T.solve('TRS',0,0,90,1,1,10,10),11,10),[10,11]));
test('zero/reflection',()=>close(T.point(T.solve('TRS',0,0,0,0,-2,0,0),3,4),[0,-8]));
test('reject',()=>{for(let args of [['TTT',0,0,0,1,1,0,0],['TRS',Infinity,0,0,1,1,0,0],['TRS',0,0,0,6,1,0,0]])a.throws(()=>T.solve(...args))});

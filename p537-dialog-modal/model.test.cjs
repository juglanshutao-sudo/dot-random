const test=require('node:test'),a=require('node:assert/strict'),m=require('./model');
test('events bounded',()=>{let l=[];for(let i=0;i<25;i++)l=m.append(l,'click','outside');a.equal(l.length,16);a.equal(l[0].kind,'click');a.equal(m.append(l,'arbitrary','outside'),l);a.equal(m.append(l,'click','secret'),l)});
test('state distinction',()=>{a.equal(m.mode(false,false),'closed');a.equal(m.mode(true,false),'nonmodal');a.equal(m.mode(true,true),'modal')});

const {test}=require('node:test'),a=require('node:assert/strict'),{crop,coverage}=require('./model.cjs');
test('cover crop exact 16:9',()=>{let r=crop(1200,1200,16/9,.5,.5,null);a.equal(r.w,1200);a.equal(r.h,675);a.equal(r.y,262.5)});
test('safe box shifts crop to protect subject',()=>{let r=crop(1200,800,1,.02,.5,{x:900,y:100,w:200,h:400});a.equal(coverage(r,{x:900,y:100,w:200,h:400}),1);a.ok(r.x>=300)});
test('too wide reports unavoidable loss',()=>{let q={x:50,y:10,w:900,h:500},r=crop(1000,600,.5,.5,.5,q);a.ok(coverage(r,q)<1);a.equal(r.w,300)});
test('all crops remain bounded with ratio',()=>{for(const r of [.2,.65,1,1.77,6])for(const x of [0,.2,1]){let c=crop(1300,800,r,x,.9);a.ok(c.x>=0&&c.y>=0&&c.x+c.w<=1300+1e-8&&c.y+c.h<=800+1e-8);a.ok(Math.abs(c.w/c.h-r)<1e-9)}});
test('invalid dimensions reject',()=>a.throws(()=>crop(0,100,1,.5,.5),/尺寸/));

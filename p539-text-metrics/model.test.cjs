const test=require('node:test'),a=require('node:assert/strict'),m=require('./model.js');
test('bounded',()=>{a.equal(m.valid('Ag j','italic 32px serif'),true);a.equal(m.valid('','32px serif'),false);a.equal(m.valid('x'.repeat(49),'32px serif'),false);a.equal(m.valid('a\na','32px serif'),false);a.equal(m.valid('hello','32px arbitrary'),false)});
test('ink extents',()=>{let p=new Uint8ClampedArray(4*5*3);p[(1*5+2)*4+3]=255;p[(2*5+4)*4+3]=64;a.deepEqual(m.bounds(p,5,3),{x0:2,y0:1,x1:5,y1:3,count:2});a.equal(m.bounds(new Uint8ClampedArray(4),1,1),null)});

const {test}=require('node:test'),a=require('node:assert/strict'),m=require('./model.js'),near=(x,y,e=1e-8)=>a(Math.abs(x-y)<e,[x,y]);let d={mode:'diag',w:1920,h:1080,diag:24,scale:100};
test('24-inch 1080p geometry',()=>{let r=m.calc(d);near(r.diagPPI,91.7877987534291);near(Math.hypot(r.wi,r.hi),24);a.deepEqual([r.ratioW,r.ratioH],[16,9]);near(r.pitchX,25.4/r.diagPPI)});
test('inverse via exact ppi',()=>{let r=m.calc(d),q=m.calc({...d,mode:'ppi',ppi:r.diagPPI});near(q.diagonal,24);near(q.cmW,r.cmW)});
test('size known, differing physical ratio warns',()=>{let r=m.calc({...d,mode:'size',cmW:50.8,cmH:25.4});near(r.ppiX,96);near(r.ppiY,108);a(r.nonSquare);near(r.diagonal,Math.hypot(20,10))});
test('ratio inverse rounding and portrait',()=>{let r=m.calc({...d,mode:'ratio',ra:3,rb:4,diag:10,ppi:100});a.deepEqual([r.w,r.h],[600,800]);near(r.diagPPI,100);a(r.estimate);a.deepEqual([r.ratioW,r.ratioH],[3,4])});
test('scale distinct from physical panel PPI',()=>{let a1=m.calc(d),a2=m.calc({...d,scale:125});near(a1.diagPPI,a2.diagPPI);near(a2.logicalW,1536);near(a2.logicalH,864);near(a2.width100,a1.width100*1.25)});
test('manufacturer 27 inch 5K rounds to 218 PPI',()=>{let r=m.calc({...d,w:5120,h:2880,diag:27});a.equal(Math.round(r.diagPPI),218);});
test('empty, fractional native pixels, invalid scale rejected',()=>{for(const patch of [{w:''},{w:1920.5},{diag:0},{scale:0},{mode:'ratio',ra:0,rb:1,ppi:100},{mode:'size',cmW:'',cmH:10}])a.throws(()=>m.calc({...d,...patch}));});

const {test}=require('node:test'),a=require('node:assert/strict'),m=require('./model.js'),base={w:200,h:100,unit:'px',x:0,y:0,vw:100,vh:100,mode:'meet',align:'xMidYMid',px:50,py:50};
const near=(x,y)=>a(Math.abs(x-y)<1e-8,[x,y]);
test('CSS unit equivalences',()=>{near(m.px(25.4,'mm'),96);near(m.px(72,'pt'),96);near(m.px(2.54,'cm'),96);near(m.px(1,'in'),96)});
test('meet/slice/none scale and offsets',()=>{let r=m.map(base);a.deepEqual([r.sx,r.sy,r.ox,r.oy,r.outX,r.outY],[1,1,50,0,100,50]);r=m.map({...base,mode:'slice'});a.deepEqual([r.sx,r.sy,r.ox,r.oy],[2,2,0,-50]);r=m.map({...base,mode:'none'});a.deepEqual([r.sx,r.sy,r.ox,r.oy],[2,1,0,0])});
test('nonzero origin and aligned scale',()=>{let r=m.map({...base,x:-25,y:20,px:-25,py:20,align:'xMaxYMax'});a.deepEqual([r.tx,r.ty,r.outX,r.outY],[125,-20,100,0]);a.equal(r.pointVisible,true);r=m.map({...base,px:-5,mode:'slice'});a.equal(r.pointVisible,false)});
test('invalid dimensions and mode',()=>{for(const patch of [{vw:0},{w:''},{unit:'%'},{align:'invalid'},{vH:0,h:-1},{h:1e7},{px:'NaN'}])a.throws(()=>m.map({...base,...patch}));});
test('safe generated SVG with numeric inputs, no script',()=>{let s=m.generate({...base,w:'25.4',h:'25.4',unit:'mm'});a(s.includes('width="25.4mm"'));a(s.includes('viewBox="0 0 100 100"'));a(!s.includes('<script'));a.throws(()=>m.generate({...base,unit:'px" onload="x'}))});

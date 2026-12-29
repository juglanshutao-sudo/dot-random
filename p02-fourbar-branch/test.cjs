const test=require('node:test'),assert=require('node:assert/strict'),M=require('./model.js');
test('closure across full rotation / both branches',()=>{for(let sign of [-1,1]){let p=M.sweep(120,40,115,90,sign);assert.equal(p.length,361);for(let a of p){assert.equal(a.kind,'ok');assert(a.residual<1e-8);assert(a.cross*sign>0);assert(a.mu>=0&&a.mu<=90)}}});
test('same circle geometry alternate branches reflect about A-D',()=>{let p=M.pose(120,40,115,90,0,1),q=M.pose(120,40,115,90,0,-1);assert(Math.abs(p.B[0]-q.B[0])<1e-9);assert(Math.abs(p.B[1]+q.B[1])<1e-9);assert.equal(p.mu,q.mu)});
test('unreachable pose and no full revolution',()=>{assert.equal(M.pose(100,80,45,50,180).kind,'unreachable');assert.equal(M.classification(100,80,45,50).full,false)});
test('change-point tangent circles and coincident circles handled',()=>{assert.equal(M.pose(100,50,70,80,180).kind,'toggle');assert.equal(M.pose(100,100,90,90,0).kind,'coincident');assert(M.classification(100,100,90,90).degenerate)});
test('invalid impossible lengths or input rejected',()=>{assert.throws(()=>M.pose(100,8,8,8,80));assert.throws(()=>M.pose(-1,1,1,1,0));assert.throws(()=>M.pose(100,40,90,90,NaN))});

test('concentric unequal circles cannot close',()=>{assert.equal(M.pose(100,100,80,90,0,1).kind,'unreachable')});

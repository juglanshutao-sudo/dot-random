const test=require('node:test'),assert=require('node:assert/strict'),M=require('./model.js');
const close=(a,b)=>assert(Math.abs(a-b)<1e-9*Math.max(1,Math.abs(b)));
test('one million rev at C gives prescribed rating life',()=>{let r=M.life([{hours:1,rpm:1000,load:10}],10,3);close(r.Lmillion,1);close(r.Lhours,1e6/60000);close(r.P,10)});
test('variable speed uses revolutions not time weighting',()=>{let r=M.life([{hours:1,rpm:1000,load:2},{hours:1,rpm:2000,load:4}],10,3);close(r.P,((8+2*64)/3)**(1/3));close(r.D,.06*.2**3+.12*.4**3);close(r.blocks.reduce((s,b)=>s+b.share,0),1)});
test('split same load block gives unchanged result',()=>{let a=M.life([{hours:4,rpm:200,load:10}],20,10/3),b=M.life([{hours:1,rpm:200,load:10},{hours:3,rpm:200,load:10}],20,10/3);close(a.Lhours,b.Lhours);close(a.P,b.P)});
test('stop segment contributes no rolling damage, includes downtime',()=>{let a=M.life([{hours:1,rpm:100,load:5}],10,3),b=M.life([{hours:1,rpm:100,load:5},{hours:1,rpm:0,load:100}],10,3);close(b.D,a.D);close(b.Lhours,2*a.Lhours);assert.equal(b.blocks[1].share,0)});
test('target C satisfies target hours',()=>{let t=2000,rows=[{hours:1,rpm:2000,load:4},{hours:5,rpm:200,load:2}],a=M.life(rows,10,3,t);close(M.life(rows,a.Cneeded,3,t).Lhours,t)});
test('invalid CSV and all stop rejected; zero load ideal infinity not number',()=>{for(let s of ['hours,rpm,load_kn\n1,,2','hours,rpm,load_kn\n0,100,3','hours,rpm,load_kn\n1,2,NaN'])assert.throws(()=>M.parse(s));assert.throws(()=>M.life([{hours:1,rpm:0,load:3}],10,3));assert.equal(M.life([{hours:1,rpm:100,load:0}],10,3).Lhours,null)});

test('numeric extremes and UI rating bounds rejected',()=>{let r=[{hours:1,rpm:600,load:3}];assert.throws(()=>M.life(r,1e-300,3));assert.throws(()=>M.life([{hours:1,rpm:100,load:1e-300}],10,3));assert.throws(()=>M.life(r,10,3,.1));});

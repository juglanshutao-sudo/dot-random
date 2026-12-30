const test=require('node:test'),a=require('node:assert/strict'),m=require('./core.js');
test('single centered square and tie',()=>{let s=m.measure([[24,24]],48);a.equal(s.counts[0],2304);a.deepEqual(s.next,[[24,24]]);a.equal(s.cv,0);let z=m.measure([[.5,.5],[2.5,.5]],4);a.equal(z.labels[1],0)});
test('determinism and decreasing objective',()=>{for(let k of [4,8,16,24,32])for(let seed of [0,7,4294967295]){let a1=m.run(k,seed,12);a.deepEqual(a1,m.run(k,seed,12));for(let i=0;i<a1.length;i++){let s=a1[i];a.equal(s.counts.reduce((x,y)=>x+y),2304);a.ok(s.centers.every(p=>p.every(x=>x>=.5&&x<=47.5)));if(i)a.ok(s.mse<=a1[i-1].mse+1e-12)}}});
test('bad inputs rejected',()=>{for(let arg of [[3,0,1],[33,0,1],[8,-1,1],[8,1,13],[8,1,1.5]])a.throws(()=>m.run(...arg));});

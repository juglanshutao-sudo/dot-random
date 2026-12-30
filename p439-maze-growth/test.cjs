const test=require('node:test'),a=require('node:assert/strict'),m=require('./core.js');
test('tree, deterministic and geometric',()=>{for(let n of [2,8,12,16,24]) for(let seed of [0,1,7,4294967295]) for(let type of ['dfs','prim']){let g=m.generate(n,seed,type);a.deepEqual(g,m.generate(n,seed,type));let s=m.stats(g,n);a.equal(g.length,n*n-1);a.equal(s.connected,n*n);a.equal(s.dead,2+s.branch3+2*s.branch4);a.equal(s.path.length,s.diameter+1);for(let [x,y] of g)a.ok(Math.abs(x%n-y%n)+Math.abs((x/n|0)-(y/n|0))===1)}})
test('two-by-two longest path',()=>{for(let type of ['dfs','prim'])a.equal(m.stats(m.generate(2,0,type),2).diameter,3)})
test('invalid',()=>{for(let args of [[1,1,'dfs'],[25,1,'dfs'],[8,-1,'dfs'],[8,1,'bad']])a.throws(()=>m.generate(...args))})

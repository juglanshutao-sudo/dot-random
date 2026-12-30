const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('同材等效',()=>{let z=M.solve(1,[1,1,1],[2,2,2],1,100,0);a.ok(Math.abs(z.R-Math.log(4)/(4*Math.PI))<1e-14)});
t('反向热流',()=>{let z=M.solve(1,[1,1,1],[2,3,4],1,0,100);a.ok(z.Q<0&&z.nodes[1]>0&&z.nodes[2]>z.nodes[1])});
t('等温',()=>{let z=M.solve(1,[1,1,1],[2,3,4],1,10,10);a.equal(z.Q,0);a.deepEqual(z.nodes,[10,10,10,10])});
t('薄层不丢失',()=>{let z=M.solve(100,[1e-6,1e-6,1e-6],[1,1,1],1,100,0);a.ok(z.R>0&&z.rows.every(r=>r.R>0))});
t('近邻温差',()=>{let z=M.solve(1,[1,1,1],[2,3,4],1,.1,.10000000000000002);a.ok(Math.abs(z.delta/(-2e-17)-1)<1e-14)});
t('非法',()=>{a.throws(()=>M.solve(0,[1,1,1],[1,1,1],1,100,0));a.throws(()=>M.solve(1,[0,1,1],[1,1,1],1,100,0))});
t('非等温亚正规热流下溢',()=>{for(let [a,b,sign] of [[5e-324,0,1],[0,5e-324,-1]]){let z=M.solve(.001,[100,100,100],[.001,.001,.001],.001,a,b);a===b&&console.log('unexpected');const assert=require('node:assert/strict');assert.equal(z.delta,sign*5e-324);assert.equal(z.Q,0);assert.equal(z.direction,sign);assert.equal(z.underflow,true)}});

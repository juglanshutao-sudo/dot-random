const a=require('node:assert/strict'),{test}=require('node:test'),M=require('./core.js');
test('crossings exclude shared endpoints',()=>{a.equal(M.count([[0,1],[1,0],[0,0]], [0,1,2,3,4,5]),1);a.equal(M.count([[0,1],[1,0]], [1,0,2,3,4,5]),0)});
test('all actual permutations valid',()=>{for(const g of M.cases){let z=M.run(g);for(let k of ['initial','bary','median','optimal'])a.equal(new Set(z[k].order).size,6);a.ok(z.optimal.count<=Math.min(z.bary.count,z.median.count,z.initial.count));}});

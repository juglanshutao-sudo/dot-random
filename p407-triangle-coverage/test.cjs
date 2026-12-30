const a=require('node:assert/strict'),{test}=require('node:test'),M=require('./core.js');
test('exact area and sampling',()=>{a.equal(M.area([[0,0],[1,0],[0,1]],0,0),.5);a.equal(M.sample([[0,0],[1,0],[0,1]],0,0,2),.75);a.equal(M.area([[0,0],[0,1],[1,0]],0,0),.5);a.equal(M.area([[2,2],[3,2],[2,3]],0,0),0)});
test('all samples bounded',()=>{for(const c of M.cases)for(const n of [1,2,4,8]){let z=M.run(c,n);a.equal(z.truth.length,256);a.equal(z.work,256*n*n);a.ok(z.mae>=0&&z.mae<=1);a.ok(z.truth.every(v=>v>=0&&v<=1));}});

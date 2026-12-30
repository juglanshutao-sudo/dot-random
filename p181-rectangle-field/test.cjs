const T=require('node:test'),A=require('node:assert/strict'),M=require('./core.js');
T('four deterministic unique levels',()=>{for(let i=0;i<4;i++){let p=M.level(i),s=M.solve(p);A.equal(s.length,1);A.equal(M.check(p,s[0]).done,true);A.deepEqual(M.level(i),p)}})
T('reject overlap, wrong area, missing',()=>{let p=M.level(0),s=M.solve(p)[0];A.equal(M.check(p,s.slice(1)).done,false);A.equal(M.check(p,[...s,s[0]]).valid,false);A.equal(M.check(p,[[0,0,p.n-1,p.n-1]]).valid,false)})

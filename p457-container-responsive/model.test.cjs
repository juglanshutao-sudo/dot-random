const assert=require('node:assert/strict'),M=require('./model.js'),test=require('node:test');
test('threshold edges',()=>{for(let [w,n] of [[160,1],[359,1],[360,2],[519,2],[520,3],[680,3]])assert.equal(M.expected(w),n);for(let [w,n] of [[160,1],[699,1],[700,2],[1099,2],[1100,3]])assert.equal(M.expectedMedia(w),n)});
test('valid dimensions and guard',()=>{assert.deepEqual(M.config('160','680'),[160,680]);for(let bad of ['159','681','360.2','','-1','1e3',' 360','360px','NaN'])assert.throws(()=>M.config(bad,'200'))});

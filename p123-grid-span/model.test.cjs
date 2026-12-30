const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('valid explicit boundary',()=>{let r=M.analyze(3,4,8,'A,1,1,1,4\nB,2,1,2,2');a.equal(r.valid,true);a.equal(r.used,8);a.equal(r.items[1].rowEnd,4);a.match(M.css(r),/grid-column: 1 \/ 5/)});
t('overlap counted per cell and pair',()=>{let r=M.analyze(3,3,0,'A,1,1,2,2\nB,2,2,2,2');a.equal(r.valid,false);a.equal(r.overlapCells,1);a.equal(r.pairs.length,1);a.throws(()=>M.css(r))});
t('out of bounds not allowed export',()=>{let r=M.analyze(2,2,5,'A,2,2,2,2');a.equal(r.outside.length,1);a.equal(r.valid,false);a.throws(()=>M.css(r))});
t('reject unsafe identifier and invalid input',()=>{for(let s of ['A{},1,1,1,1','A,0,1,1,1','A,1,1,1,1\nA,1,2,1,1'])a.throws(()=>M.analyze(2,2,4,s));a.throws(()=>M.analyze('',2,4,''))});
t('adjacent not overlap',()=>{let r=M.analyze(1,2,0,'A,1,1,1,1\nB,1,2,1,1');a.equal(r.overlapCells,0);a.equal(r.valid,true)});

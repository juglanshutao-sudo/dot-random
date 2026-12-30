const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('3 binary full pairwise',()=>{let p=M.parse('a:0,1\nb:0,1\nc:0,1'),r=M.generate(p);a.equal(r.rows.length,4);a.equal(M.cover(p,r.rows).missing.length,0)});
t('mixed cardinality independent count',()=>{let p=M.parse('a:x,y,z\nb:1,2\nc:q,r,s,t');let r=M.generate(p);a.equal(r.cover.total,6+12+8);a.equal(r.cover.covered,26);a.ok(r.rows.length<=24)});
t('missing pairs from partial input',()=>{let p=M.parse('a:0,1\nb:0,1');let r=M.cover(p,[[0,0]]);a.equal(r.covered,1);a.equal(r.missing.length,3)});
t('deterministic / duplicate value invalid',()=>{let p=M.parse('a:0,1\nb:0,1\nc:0,1');a.deepEqual(M.generate(p),M.generate(p));a.throws(()=>M.parse('a:x,x\nb:y,z'))});
t('fixture parsing and validation',()=>{let p=M.parse('a:0,1\nb:X,Y');a.deepEqual(M.parseRows(p,'1|Y'),[[1,1]]);a.throws(()=>M.parseRows(p,'0|Z'));a.throws(()=>M.cover(p,[[0,3]]))});

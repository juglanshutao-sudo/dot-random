const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('exact decimal sums',()=>{let r=M.aggregate(M.parse('a\tb\tvalue\nx\ty\t0.1\nx\ty\t0.2\nx\tz\t-0.3'),'include','skip');a.equal(M.fmt(r.grand.sum),'0');a.equal(M.fmt(r.matrix[0][0].sum),'0.3');a.equal(r.verified,true)});
t('missing groups and values',()=>{let rows=M.parse('a\tb\tv\n\ty\t1\nx\ty\t');let r=M.aggregate(rows,'include','skip');a.equal(r.keysA[0],null);a.equal(r.grand.n,1);a.equal(r.grand.missing,1);a.equal(M.aggregate(rows,'drop','zero').grand.n,1);});
t('reject numeric lexical and malformed rows',()=>{for(let s of ['1e3','2x','NaN','Infinity','0.00001'])a.throws(()=>M.parse('a\tb\tv\nx\ty\t'+s));a.throws(()=>M.parse('a\tb\tv\nx\ty'))});
t('null distinct from apparent label and totals',()=>{let r=M.aggregate(M.parse('a\tb\tv\n\tz\t4\n(缺失)\tz\t5\na\tz\t6'),'include','skip');a.equal(r.keysA.length,3);a.equal(M.fmt(r.grand.sum),'15');a.equal(r.rowTotals.length,3);});
t('all blank value remains no valid numbers',()=>{let r=M.aggregate(M.parse('a\tb\tv\nx\ty\t'),'include','skip');a.equal(r.grand.n,0);a.equal(r.grand.missing,1);a.equal(r.verified,true)});

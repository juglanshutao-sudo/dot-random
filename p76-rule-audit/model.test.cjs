const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('complete disjoint',()=>{let r=M.audit(M.parse('a,b','0,-|A\n1,-|B'));a.equal(r.counts.唯一,4);a.equal(r.counts.缺口,0)});
t('same and different overlapping outputs',()=>{let r=M.audit(M.parse('a,b','0,-|A\n0,0|A\n0,1|B'));a.equal(r.counts.同值重叠,1);a.equal(r.counts.冲突,1);a.equal(r.counts.缺口,2);a.equal(r.rules[1].redundant,true)});
t('combined redundancy not just pairwise',()=>{let r=M.audit(M.parse('a,b','-,-|A\n0,-|A\n1,-|A'));a.ok(r.rules.every(x=>x.redundant));});
t('empty rules all missing',()=>a.equal(M.audit(M.parse('a,b','')).counts.缺口,4));
t('validate variables patterns output',()=>{for(let x of [['a,a','0,1|A'],['a','2|A'],['a','0|'],['a','0|A|B']])a.throws(()=>M.parse(...x))});

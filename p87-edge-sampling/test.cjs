const t=require('node:test'),a=require('node:assert/strict'),c=require('./core');
t('analytic half pixel and reference',()=>{let q=[[.25,.25],[.75,.25],[.75,.75],[.25,.75]];a.equal(c.exact(q)[0],.25);a.equal(c.coverage(q,4)[0],.25);a.equal(c.highReference(q)[0],.25)})
t('exact total polygon area conservation',()=>{for(let k=0;k<2;k++)for(let i=0;i<20;i++){let q=c.shape(k,i),v=c.exact(q).reduce((s,v)=>s+v,0);a.ok(Math.abs(c.area(q)-v)<1e-8);a.ok(c.errors(c.highReference(q),c.exact(q)).mae<.002)}})
t('deterministic full experiments',()=>{let r=c.experiment();a.equal(r.length,32);a.deepEqual(r,c.experiment());a.ok(r.every(x=>x.edgeN>0))})

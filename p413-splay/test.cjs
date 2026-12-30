const {test}=require('node:test'),a=require('node:assert/strict'),{run,make}=require('./model');
test('fixed access and invariants',()=>{for(let s=0;s<20;s++)for(const mode of ['random','hot','sorted']){let x=make(30,200,s,mode),r=run(x.keys,x.queries);a.equal(r.rows.length,200);for(let i=0;i<200;i++)a.equal(r.rows[i].found,x.keys.includes(x.queries[i]));a.equal(r.splayKeys.length,30)}});
test('boundaries',()=>{a.equal(run([1],[2]).rows[0].found,false);a.throws(()=>run([1,1],[1]));a.equal(run([1,2,3],[3]).rows[0].splay,3);});

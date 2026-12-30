const t=require('node:test'),a=require('node:assert/strict'),c=require('./core')
t('all free hexominoes and 11 nets',()=>{let q=c.generate();a.equal(q.length,35);a.equal(new Set(q.map(c.canonical)).size,35);a.equal(q.filter(s=>c.fold(s).valid).length,11)})
t('known cross net and straight invalid',()=>{let q=[[0,0],[1,0],[2,0],[3,0],[1,-1],[1,1]],v=c.fold(q);a.ok(v.valid);a.equal(v.unique,6);a.equal(v.edges,5);a.equal(c.fold(Array.from({length:6},(_,i)=>[i,0])).valid,false);a.equal(c.fold([[0,0],[1,0],[0,1],[1,1],[0,2],[1,2]]).valid,false)})
t('SVG cut/fold counts and physical width',()=>{let q=c.generate().find(v=>c.fold(v).valid),s=c.svg(q,25);a.equal((s.match(/stroke-dasharray/g)||[]).length,5);a.equal((s.match(/<line/g)||[]).length,19);a.match(s,/width="\d+mm"/)})

const {test}=require('node:test'),a=require('node:assert/strict'),{audit}=require('./model.cjs');
const plan='A1\tVCC\nA2\tGND\nB1\tVCC\nB2\tGND\nB3\tNC';
test('correct edges',()=>{const r=audit(plan,'A1\tB1\nA2\tB2');a.equal(r.issues.length,0);a.equal(r.groups.length,2)});
test('swapped wires',()=>{const r=audit(plan,'A1\tB2\nA2\tB1');a.equal(r.issues.filter(x=>x.kind==='SHORT').length,2);a.equal(r.issues.filter(x=>x.kind==='OPEN').length,2)});
test('same network chained; no false open',()=>a.equal(audit('A1\tX\nB1\tX\nC1\tX','C1\tB1\nA1\tB1').issues.length,0));
test('NC and unknown endpoints',()=>{let r=audit(plan,'A1\tB3\nA2\tZ7');a.ok(r.issues.some(x=>x.kind==='NC'));a.ok(r.issues.some(x=>x.kind==='UNKNOWN'))});
test('duplicate pins hard error',()=>a.throws(()=>audit('A1\tVCC\nA1\tGND',''),/重复/));
test('unobserved pins imply open across expected group',()=>a.equal(audit(plan,'A1\tB1').issues.filter(x=>x.kind==='OPEN').length,1));

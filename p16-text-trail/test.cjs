const a=require('node:assert/strict');const m=require('./model.js');
a.deepEqual(m.tokenize("ＡＢＣ 测试"),['abc','测','试','测试']);a.deepEqual(m.tokenize("abc测温"),['abc','测','温','测温']);
const x='# 温度\n温度传感器校准\n\n# 电机\n电机转速和扭矩\n# 控制\n电机转速控制：速度';
let idx=m.build(x),r=m.search(idx,'扭矩');a.equal(r[0].title,'电机');a.equal(r[0].start,5);a.equal(r[0].end,5);a.equal(r[0].score,r[0].contributions.reduce((s,z)=>s+z.score,0));
a.equal(m.search(idx,'unfindable').length,0);a.equal(m.search(idx,'')[0],undefined);a.deepEqual(m.search(idx,'转速'),m.search(idx,'转速'));
let out=JSON.parse(m.exportEvidence([r[0]],'扭矩'));a.equal(out.selected[0].original,'电机转速和扭矩');a.equal(out.selected[0].lines[0],5);a.throws(()=>m.build('# 空白'));a.throws(()=>m.search(idx,'电机',1,-.1));
console.log(JSON.stringify({tests:'NFKC/CJK, exact ranking, line citations, score decomposition, stable order, no matches, original evidence roundtrip, invalid input',top:r[0]},null,2));

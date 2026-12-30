const t=require('node:test'),a=require('node:assert/strict'),M=require('./model.js');
t('start punctuation fixed',()=>{let r=M.compare('甲乙丙，丁戊',3);a.equal(r.naive.issues.length,1);a.equal(r.smart.issues.length,0);a.equal(r.smart.lines.join(''),'甲乙丙，丁戊')});
t('end opening punctuation',()=>{let r=M.compare('甲乙（丙丁）',3);a.equal(r.naive.issues.length,1);a.equal(r.smart.issues.length,0)});
t('hard break kept, unsatisfiable flagged',()=>{let r=M.compare('，甲\n乙（',4);a.equal(r.smart.issues.length,2);a.equal(r.smart.paragraphs.length,2)});
t('ASCII half and grapheme cluster',()=>{a.equal(M.width('AB甲'),2);a.equal(M.width('e\u0301'),.5);a.equal(M.width('👨‍👩‍👧'),1)});
t('paired punctuation and input limits',()=>{let r=M.compare('甲乙……丙丁',3);a.ok(r.smart.issues.length<=r.naive.issues.length);a.throws(()=>M.compare('a',0));a.throws(()=>M.compare('a',NaN));});

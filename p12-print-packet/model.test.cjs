const {test}=require('node:test'),a=require('node:assert/strict'),{ranges,impose}=require('./model.cjs');
test('ordered range parsing',()=>a.deepEqual(ranges('1-3,8,6-4',8),[1,2,3,8,6,5,4]));
test('all and limits',()=>{a.deepEqual(ranges('*',3),[1,2,3]);a.throws(()=>ranges('0,4',3),/越界/);a.throws(()=>ranges('1-2,2',3),/重复/)});
test('recto start adds one blank; ending blank included',()=>{const r=impose('题库|8|1-3|recto\n讲义|9|4-6|recto');a.equal(r.blanks,2);a.equal(r.sheets.length,4);a.equal(r.sheets[1].back.blank,true);a.equal(r.sheets[2].front.page,4)});
test('single sheets and flow preserve reading order',()=>{let r=impose('A|3|1-2|single\nB|4|3,2|flow');a.equal(r.sheets.length,3);a.equal(r.sheets[0].back.blank,true);a.equal(r.sheets[2].back.page,2)});
test('cross-line repeat noted (not silently dropped)',()=>{let r=impose('A|3|1,2|flow\nA|3|2|flow');a.equal(r.repeated.length,1);a.equal(r.sources,3)});
test('malformed row and excessive pages reject',()=>{a.throws(()=>impose('A|3|1|bad'),/模式/);a.throws(()=>ranges('*',10001),/页数/)});

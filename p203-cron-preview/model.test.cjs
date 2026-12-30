const test=require('node:test'),a=require('node:assert/strict'),C=require('./model.js');
test('steps',()=>a.deepEqual(C.preview('*/15 8-9 * * *','2027-01-01T08:00',3).next,['2027-01-01T08:15Z','2027-01-01T08:30Z','2027-01-01T08:45Z']));
test('OR',()=>a.deepEqual(C.preview('0 0 13 * 5','2027-01-01T00:00',3).next,['2027-01-08T00:00Z','2027-01-13T00:00Z','2027-01-15T00:00Z']));
test('leap',()=>a.equal(C.preview('0 0 29 2 *','2027-03-01T00:00',1).next[0],'2028-02-29T00:00Z'));
test('none',()=>a.equal(C.preview('0 0 31 2 *','2027-01-01T00:00',1).next.length,0));
test('invalid and Sunday',()=>{a.equal(C.preview('0 0 * * 7','2027-01-01T00:00',1).next[0],'2027-01-03T00:00Z');for(let s of ['60 * * * *','0 0 */2 * *','0 0 * * 8','0 0 * 12-1 *','*/0 * * * *','0 0 * * * extra'])a.throws(()=>C.preview(s,'2027-01-01T00:00',1));a.throws(()=>C.preview('* * * * *','2027-02-30T00:00',1))});

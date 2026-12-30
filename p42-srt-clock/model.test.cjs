const {test}=require('node:test'),a=require('node:assert/strict'),m=require('./model.js');
const sample='1\n00:00:02,000 --> 00:00:03,500\n你好\n\n2\n00:00:03,200 --> 00:00:05,000\n第二句\n';
test('time roundtrip',()=>{for(let n of [0,1000,3599999,3600000,359999999])a.equal(m.parseTime(m.time(n)),n);a.equal(m.parseTime('00:60:00,000'),null);a.throws(()=>m.time(-1))});
test('parse warning overlap',()=>{const r=m.parse(sample);a.equal(r.blocks.length,2);a.equal(r.issues.filter(x=>x.type==='warn').length,1);a.equal(r.blocks[0].text,'你好')});
test('exact offset keeps non-time bytes and line endings',()=>{const s='\uFEFF1\r\n00:00:02,100 \t--> 00:00:03,000  \r\nx & y\r\n\r\n2\r\n00:00:03,000 --> 00:00:04,000\r\n  z  \r\n';const r=m.shift(s,100);a.equal(r,s.replace('02,100','02,200').replaceAll('03,000','03,100').replace('04,000','04,100'));a.equal(m.shift(r,-100),s)});
test('reject malformed, negative, fractional, overflow',()=>{a.throws(()=>m.shift(sample,-2001));a.throws(()=>m.shift(sample,1.25));a.throws(()=>m.shift('1\n00:60:00,000 --> 00:59:59,999\nx',0));a.throws(()=>m.shift('',0));a.throws(()=>m.shift('1\n99:59:58,999 --> 99:59:59,999\nx',1));});
test('duplicate and nested overlaps',()=>{const r=m.parse('1\n00:00:00,000 --> 00:00:10,000\nx\n\n1\n00:00:01,000 --> 00:00:02,000\ny\n\n3\n00:00:03,000 --> 00:00:04,000\nz');a.equal(r.issues.length,3)});
